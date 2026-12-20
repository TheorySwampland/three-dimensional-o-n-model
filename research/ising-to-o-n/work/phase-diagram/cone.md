# Q1　扩散尺度的变温估计

沿用[直接变温](relaxation.md)的单点热浴、初态 $\nu_\beta$、目标逆温 $\theta$、演化时间 $u$ 和 $M(u)=\nu_\beta P_u^\theta s_0^1$，其中初态磁化为 $m_\beta e_1$。设 $N\ge3$，$\beta,\theta$ 落在固定正紧区间 $J$，$\Delta=|\theta-\beta|$，$T=1+u$。

**定理。** 有只依赖 $N,J$ 的 $c,C>0$，使
$$
 \boxed{\qquad
 \Delta T^2\le c\quad\Longrightarrow\quad
       |M(u)-m_\beta|\le C\,m_\beta\,\Delta T^2 .
 \qquad}                                                           \tag{1}
$$
这里允许温差非零，且在 $m_\beta\downarrow0$ 时仍是相对界。若 $\theta>\beta,\ m_\beta>0,\ m_\theta<m_\beta/2$，由[弛豫式 (1)](relaxation.md)首次减半时间有限，而 (1) 给出
$$
                  u_{1/2}\ge c'\Delta^{-1/2}-1 .                   \tag{2}
$$
这加强了原来的 $\Delta^{-1/4}$ 下界。下面用到两次空间截断，先在 $T$ 阶截断提议过程，再用平方根波动方程把主要贡献缩到 $\sqrt T$ 阶。后一尺度上还要对起始观测作空间平均。

## 一　有限盒中的梯度波动方程

取 $\Lambda_r=[-r,r]^3\cap\mathbb Z^3$。只更新盒内，固定任意外部 $\xi$。记 $\mu_t$ 为这个盒内逆温 $t$ 的 Gibbs 条件律，$U_r$ 是有至少一端在盒内的无向边点积和，故密度正比于 $e^{tU_r}$。以下有限盒估计对 $\xi$ 一致。

在 $\mathcal H=L^2(\mu_\theta)$ 上，写 $\gamma_i$ 为第 $i$ 点的条件期望，$a_i=\Phi(\theta|S_i|)$ 是热浴速率，定义
$$
 A_i=\sqrt{a_i}(1-\gamma_i),\qquad
 A f=(A_i f)_{i\in\Lambda_r},\qquad H=A^*A=-L_{\theta,r}.
$$
$\gamma_i$ 是正交投影且与 $a_i$ 对易，故每个 $A_i$ 自伴、范数一致有界，非相邻的不同点有 $A_i A_j=A_j A_i$。给盒内点排一个序，对向量 $w\in\bigoplus_i\mathcal H$ 设
$$
       (B w)_{ij}=A_i w_j-A_j w_i,\qquad
                        i<j,\quad |i-j|_1>1 .
$$
于是 $BA=0$。令
$$
    K=AA^*+B^*B,\qquad D=\operatorname{diag}(K_{ii}),\qquad W=K-D .
$$
有 $K,D\ge0$，$KA=AH$。在 $i,j$ 不相邻且不同时，$K_{ij}=A_iA_j-A_jA_i=0$。其余非对角块范数一致有界，故 $\|W\|\le C_0$。不要求对角部分有体积无关的范数界。这一消去保证梯度波的格点指标只能逐边传播。

令 $R=\lceil\sqrt T\rceil$，$X=|\Lambda_R|^{-1}\sum_{i\in\Lambda_R}s_i^1$。按平移不变性 $\nu_\beta P_u^\theta X=M(u)$。由 $KA=AH$ 及幂级数，
$$
       w(s):=A\cos(s\sqrt H)X=\cos(s\sqrt K)AX .
$$
初始向量 $AX$ 的格点指标只在 $\Lambda_R$ 内非零，且 $\|AX\|\le C R^{-3/2}$。设 $r\ge4R$ 为偶数，$P$ 表示只保留 $\Lambda_r\setminus\Lambda_{r/2}$ 上的格点指标。则存在固定 $\eta,c_1>0$ 使
$$
     |s|\le\eta r\quad\Longrightarrow\quad
                \|P w(s)\|\le C e^{-c_1r}\|AX\| .                  \tag{3}
$$
事实上取 $s\ge0$，波动方程给出
$$
 w(s)=\cos(s\sqrt D)AX-
       \int_0^s\frac{\sin((s-v)\sqrt D)}{\sqrt D}Ww(v)\,dv .
$$
零谱点取连续值。两个对角算子范数分别至多一与 $s-v$。迭代后含 $j$ 个 $W$ 的项范数至多
$C_0^j s^{2j}\|AX\|/(2j)!$，余项由同样的界及 $\|w(v)\|\le\|AX\|$ 趋零。前 $r/4$ 步以内不能进入外半环。由 $(2j)!\ge(2j/e)^{2j}$，取 $\eta$ 足够小即得 (3)。

记 $H'=\sum_{i\in\Lambda_{r/2}} A_i^2$，仍作用于整个 $\mathcal H$。它对应仅在内盒更新。两份标量波之差满足初值和初速度都为零的方程，左侧算子为 $\partial_s^2+H'$，右侧为 $-A^*P w(s)$。用 $\|A^*\|\le C r^{3/2}$，再作一次上述正弦积分，吸收多项式因子，得
$$
 \|(\cos(s\sqrt H)-\cos(s\sqrt{H'}))X\|
                  \le C e^{-c_2r}\qquad (|s|\le\eta r).            \tag{4}
$$

## 二　保留温差和窗口因子

在固定的外部条件下写
$$
  G_r(\xi)=\mu_\beta[(P_{u,r}^\theta-P_{u,r/2}^\theta)X],
       \qquad f=d\mu_\beta/d\mu_\theta .
$$
$G_r$ 只依赖 $\Lambda_r$ 的外邻点。$P_{u,r/2}^\theta$ 的外部也冻结于初态。$\nu_\beta$ 下对该演化差取期望，等于对 $G_r$ 取期望。

有
$$
 \|f-1\|_2\le C\Delta r^3e^{C\Delta r^3},\qquad
 \|Af\|\le C\Delta r^{3/2} e^{C\Delta r^3}.                         \tag{5}
$$
第一式是有限盒总点积和的振幅界，第二式用改变一个自旋时 $\log f$ 的变化至多 $12\Delta$ 再平方求和。

令 $s$ 为方差 $2u$ 的中心实高斯量。用
$\mathbb E_s \cos(s\sqrt H)=e^{-uH}$，以及 $H,H'$ 均消去常数，得
$$
 G_r=\mathbb E_s\langle f-1,(\cos(s\sqrt H)-\cos(s\sqrt{H'}))X\rangle .
$$
在 $|s|\le\eta r$ 使用 (4) 与 (5) 第一式。在其余部分对两项各减去恒等算子。由 $|1-\cos(s\sqrt\lambda)|\le s^2\lambda/2$ 及谱定理，第一项绝对值至多为 $s^2\|Af\|\|AX\|/2$，另一项同样成立。再用 $\mathbb E_s[s^2\mathbf1_{|s|>\eta r}]\le CT e^{-c_3 r^2/T}$，得到
$$
 |G_r|\le C\Delta e^{C\Delta r^3}
       [r^3 e^{-c_2 r}+T(r/R)^{3/2} e^{-c_3r^2/T}].               \tag{6}
$$
对于首个盒 $r=2R$，把内盒演化换成恒等算子，记相应读数为 $G_{2R}^0$。直接在所有 $s$ 用第二种估计，得到
$$
                    |G_{2R}^0|\le C\Delta T e^{C\Delta (2R)^3}.     \tag{7}
$$

## 三　截断半径与求和

取 $L$ 为 $2R,4R,8R,\ldots$ 中首个不小于 $C_4 T$ 的数，$C_4$ 充分大且固定。用[提议时钟和路径导数](relaxation.md#四任意时间的相对界)，对每个整数 $l\ge L$ 有
$$
          \|(P_{u,l+1}^\theta-P_{u,l}^\theta)X
              -(P_{u,l+1}^\beta-P_{u,l}^\beta)X\|_\infty
                   \le C\Delta e^{-c_5 l}.                         \tag{8}
$$
具体地，对窗口内每个起点，依赖路径要走至少 $l-R\ge l/2$ 步才可能看到区别，时钟事件概率至多 $(6A_0u)^{l-R}/(l-R)!$，$A_0$ 是统一提议速率。取路径对数导数的二阶矩根号至多 $C\sqrt{u(l+2)^3}$，由 Cauchy–Schwarz 再对参数积分，最后在窗口平均即可。$\beta$ 两项的初态均值互相抵消。

每个 $G_r$、$G_{2R}^0$ 和 (8) 左侧取范数前的函数都在全局第一分量反射下变号。对半径 $l$ 支撑的这类函数 $g$，有
$$
         |\nu_\beta g|\le C m_\beta(1+l)^2\|g\|_\infty              \tag{9}
$$
见[局部奇函数的面积界](relaxation.md#一局部奇函数只需付边界面积)。应用于 (8) 后将全部 $l\ge L$ 相加，代价至多 $C m_\beta\Delta e^{-c_6 L}$。

在 $r\le L\le 2C_4 T$ 上，取 (1) 的常数 $c$ 足够小，则
$$
        C\Delta r^3\le \tfrac12\min\{c_2r,c_3 r^2/T\} .
$$
因此 (6) 中指数增长被吸收，(7) 中指数因子有界。把 (9) 用到 (6)、(7)，按二倍半径相加，得到
$$
 \begin{aligned}
   |M(u)-m_\beta|
    &\le C m_\beta\Delta
       \left[1+R^2 T+
        \sum_{r=4R,8R,\ldots,L}
          \left(r^5 e^{-c_7r}+T r^2 (r/R)^{3/2} e^{-c_7 r^2/T}\right)\right]\\
    &\le C' m_\beta\Delta T^2 .
 \end{aligned}
$$
最后一步用 $R\asymp\sqrt T$。这里先条件于每个盒的外部，再在原 Gibbs 态下取期望，故不同半径的相邻演化项严格相消。全程既没有固定一张跨温度通用的振幅表，也没有假设中间时刻是 Gibbs 态。

对固定 $u$，目标逆温处的导数存在，见[提议过程式 (7)](relaxation.md)。因此在 $\theta=\beta$ 处也有 $|\partial_\theta M(u)|\le C m_\beta(1+u)^2$。以上界尚不能在固定正温差下控制 $u\to\infty$。
