# 一条单位荷方柱同时测两种半径一投影

**研究推导，待复核。** 在三维最近邻临界自由 XY 取 W。以第一轴为时间，第二、三轴为横向。在同一宽 $W_0$ 的正方周期横截面上取总荷一的首态。以下的单次首态测量对两种一圈给出相同的正几何系数。与[零荷真空的两个导数](cylinder.md)不同，这里只比较**一枚**原格一圈与后续一层的部分净荷。两份局部模板均固定在原格。最后对面元型得到正、负两种过渡的精确公式，起始步的极限严格为正。

## 割面首态

横截面 $\Lambda=(\mathbb Z/W_0\mathbb Z)^2$，写 $b=e_2$，$\beta=\beta_\chi$。层角为 $\theta$，置
$$
  V(\theta)=\exp\left(\beta\sum_{x\sim y\text{ 横键}}
                           \cos(\theta_y-\theta_x)\right),
 \qquad D_q=\prod_{x\in\Lambda} I_{q_x}(\beta).
$$
$I_j$ 为 $e^{\beta\cos}$ 的第 $j$ 个 Fourier 系数，$D$ 为该对角矩阵。用乘积 Haar，整数表基为 $\exp(i q\cdot\theta)$，记
$$
        A=V^{1/2}D V^{1/2},\qquad B=D^{1/2} V D^{1/2}.
$$
两者在各荷空间有相同的非零特征值。对总荷 $k$ 记最大特征值为 $\lambda_k$，单位特征向量为 $\psi_k,\varphi_k$，分别属于 $A,B$，取正的 Fourier 系数。在每个固定总荷上，两个矩阵的所有项均严格正，因为横图连通，任一零和表可经横键的整数定向实现。由紧性及 Rayleigh 商取模可知首值单重。特别地
$$
       B_{q,q'}=\sqrt{D_q D_{q'}}\,\widehat V(q-q'),\qquad
       \varphi_k=\lambda_k^{-1/2}D^{1/2}V^{1/2}\psi_k .
$$
这里 $\widehat V$ 按整张表的积 Haar 取 Fourier 系数。两种转移及荷约定亦见[整层传递](../lee/spectrum.md#传递算子)和[时间边中点](../large-charge/crossing.md)。

用 $\langle Y\rangle_k$ 表在 $A$ 的有限时间片内部插入局部角函数 $Y$，两端夹 $\psi_k$，再除相应步数的 $\lambda_k$。这份配对对平移不变，允许插入时域包含相邻两层。它在角变量上可以有相位。对正向时间键流 $j_1(x)=\beta\sin(\theta_{x+e_1}-\theta_x)$，由 Fourier 分部积分，
$$
                  \langle j_1(x)\rangle_k=\frac{i k}{W_0^2}.         \tag{1}
$$
确实所用时间割面上 $D_q$ 被换为 $i q_x D_q$，对横点求和后有 $\sum q_x=k$。

### 单位荷的能量

有
$$
                      0<\log(\lambda_0/\lambda_1)\le C/W_0 .        \tag{2}
$$
严格性来自 $A$ 的角核严格正及首向量旋转不变。取 $t=\lfloor\delta W_0\rfloor$，$\delta>0$ 充分小，$Z_x=e^{i\theta_x}$。在柱真空中令
$$
        g_j=\langle\bar Z_0 Z_{je_1}\rangle_0
            =\langle Z_0\psi_0,(A/\lambda_0)^j Z_0\psi_0\rangle .
$$
$j=t,2t$ 时有 $g_j\asymp z_t^{-2}$，$z_t=z(1/t)$。说明下界。中心化读数
$Y=\cos(\theta_0-\theta_{je_1})-G(je_1)$ 在半径 $4j$ 的自由壁预测至多 $C z_j^{-2}$，由两只互离磁点小盒先预测再切开取得。用[任意单态的热幂传递 (2)](../xy-cft/temperature/template.md#结论)到 $\lfloor W_0/20\rfloor$，再用[周期续接 (1)](../xy-cft/screen/period.md)，得
$$
               |g_j-G(je_1)|\le C(j/W_0)^\alpha z_j^{-2}
$$
某个 $\alpha>0$。这里取有限时间柱极限到真空，$G$ 是全格点积二点。取 $\delta$ 充分小后得两侧界。由于 $g_{2t}\le(\lambda_1/\lambda_0)^t g_t$，即得 (2)。

### 首态直接读流系数

取支在 $Q_l$ 的局部实角函数 $Y$，$l\ge1$。以 $\Pi_1P_{\det}$ 表内部行列式投影及第一轴单奇字符。则
$$
 \boxed{\quad
   \left|\frac{W_0^2}{i}\langle Y\rangle_1-\Lambda_1(Y)\right|
    \le C(l/W_0)^\eta\,l^2 m_l(\Pi_1 P_{\det}Y)
    \quad\text{若 }Y=P_{\det}Y,\quad W_0\ge C_0 l .
       \quad}                                                       \tag{3}
$$
左端第一项也可以直接取 $Y$ 的内部行列式部分。$\Lambda_1$ 是[整数弦的泛函 (1)–(6)](length.md)，$m_l$ 是[自由壁一阶预测](../xy-cft/stress/gate.md)。

事实上横向反射保持首态，时间反射将配对复共轭。后者等于内部角反射，因为首态在 Fourier 基中实。故一枚实内部行列式读数的期望等于先投到第一轴奇、其余轴偶的值。取 $l'=\lfloor c W_0\rfloor$，$c>0$ 固定充分小。在两端留下 $8l'$ 的时间，用[周期热板范数](../xy-cft/screen/period.md#固定形状周期图)和 (2)，给出
$$
              |\langle U\rangle_1|\le C m_{l'}(U)
$$
对支在 $Q_{l'/2}$ 的读数成立。确实在真空单位中板范数有该上盖，换成单位荷的首值只乘 $(\lambda_0/\lambda_1)^{16l'}$。对 $\Pi_1P_{\det}Y-\Lambda_1(Y)j_1^\circ$ 用[一致余幂 (5)](length.md#单分量的有号泛函)和 (1)，得 (3)。这里 $j_1^\circ$ 是一前一后键的平均。

## 同一个正因子

取
$$
  X_D=P_1-P_2,\qquad
  X_F=s_0\cdot s_{e_1+b}-s_b\cdot s_{e_1}.
$$
$X_F$ 为单个面元，和四面平均有同一投影 $L_{F_{12}}$ 及零系数时的严格余幂，见[单面元换心](wall.md#单面元和方格边)。写 $L_D=L_{X_D}, L_F=L_{F_{12}}$。以 $y,z$ 表两横坐标，用区间 $(-W_0/2,W_0/2]$ 内的代表。第 $r$ 个时间割面从 $r$ 连到 $r+1$，令
$$
 \Gamma_D=\{(y,z)\in\Lambda: |y|\le r\},\qquad
 \Gamma_F=\{(y,z)\in\Lambda: y\ge1\},\qquad
                 Q_\Gamma(r)=\frac1i\sum_{(y,z)\in\Gamma} j_1(r,y,z) .
$$
$Q_\Gamma$ 在配对中恰是该割面的实整数荷和。取任意 $1\ll r\ll W_0$，有
$$
 \boxed{\quad
   r W_0^2
      \begin{pmatrix}
        \langle X_D Q_{\Gamma_D}(r)\rangle_1\\
        2\langle X_F Q_{\Gamma_F}(r)\rangle_1
      \end{pmatrix}
         \ \longrightarrow\ \frac{1+\lambda/s}{\pi}
                     \begin{pmatrix}L_D\\ L_F\end{pmatrix},
                \qquad s=3C_J/(4\pi).
        \quad}                                                      \tag{4}
$$
由[三点核的严格界](strict.md)，几何因子在 $(1/\pi,5/(4\pi))$ 中。分别在左端减去两个均值的乘积不改极限。取 $W_0=r^2$ 即可。若某一系数为零，相应行在此宽度有 $O(r^{-\eta'})$ 的余幂。

具体地，取 $x=(r,y,z)$，$d=|x|$。在 $d\le c'W_0$，用 (3) 于 $Y=X_\tau j_1(x)$，由[流和应力的预测界](torque.md#球面上的远端)有
$$
        \frac{W_0^2}{i}\langle X_\tau j_1(x)\rangle_1
                 =\Lambda_1(X_\tau j_1(x))
                         +O((d/W_0)^\eta d^{-3}).                 \tag{5}
$$
固定面元的平移和二阶差分不改该估计的幂次。$L_\tau=0$ 时两项均多付 $d^{-\eta'}$。对 $d>c'W_0$ 两读数用时间两侧留白的联合板，横向有正比例的分隔。按[板的重复相乘](../xy-cft/stress/sandwich.md#重复相乘)，每张板的两处可各自预测到 $c''W_0$ 的壁再切开两盒。得到 $|\langle X_\tau j_1(x)\rangle_1|\le C W_0^{-5}$，零系数时再多相应幂次。乘回 $rW_0^2$ 并求和，这个远区只付 $O(r/W_0)$。小 $d$ 的误差用 $\eta<1$ 求和只付 $O((r/W_0)^\eta)$。单独的 $\langle X_\tau\rangle_1=O(W_0^{-3})$，由 (1) 即知减均值的代价。这样可用全格 $\Lambda_1$ 的渐近式逐方向积分。

面元型用[平面流函数 (4)–(6)](stream.md#补回原格接触)，从 $y=1$ 起向上读 $J_1^*$ 正好是 $-h((r+1/2,1/2))$，$a_*=1/2$。对角型由[应力与两流 (2)](torque.md#球面上的远端)，在 $\omega=x/d$ 有
$$
    d^3\Lambda_1(X_D j_1(x))
        =\frac{L_D}{C_J}
             \big[(s-3\lambda+5\lambda\omega_1^2)
                       (\omega_1^2-\omega_2^2)
                         +4\lambda\omega_1^2-2\lambda\big]+o(1).
$$
按 $z$ 在实线上积分，主项成为
$$
     \frac{4L_D}{3C_J}\,\partial_y
                \left[y\left(\frac{s}{r^2+y^2}
                       +\frac{2\lambda r^2}{(r^2+y^2)^2}\right)\right].
$$
从 $-r$ 积到 $r$ 再乘 $r$ 给出 (4) 的第一行。

## 一条实概率链

以下所有表的总荷均为一，写 $\varphi=\varphi_1$。取可逆平稳链 $Q_j$，
$$
      \pi(q)=\varphi(q)^2,\qquad
      K(q,q')=\frac{B_{q,q'}\varphi(q')}{\lambda_1\varphi(q)},\qquad
      N_\Gamma(q)=\sum_{x\in\Gamma}q_x .
$$
在时间割面 $j$ 插入整数表的函数即在这条链的第 $j$ 步读取。这里各 $Q_j$ 的坐标允许正负。以 $\delta_x$ 表单点表，记
$$
       d(m)=I'_m(\beta)/I_m(\beta),\qquad
       U_\pm(h)=\frac{\widehat V(h+\delta_0-\delta_{\pm b})
                       +\widehat V(h-\delta_0+\delta_{\pm b})}
                          {2\widehat V(h)} .
$$
则 (4) 第一行用的未缩放期望，对 $r\ge1$ 恰为
$$
 \frac12 E_\pi\big[
      \{d(Q_0(0))+d(Q_{-1}(0))
        -U_+(Q_{-1}-Q_0)-U_-(Q_{-1}-Q_0)\}\,N_{\Gamma_D}(Q_r)\big].
                                                                    \tag{6}
$$
两时间键各把一项 $D_q$ 对该键强度求导。两横键改动的是第零时间层，恰把 $\widehat V$ 的频率各向两侧移一份。

对面元型，取 $\Gamma=\Gamma_F$，
$$
        q'=q-\delta_0+\delta_b,\quad
        Y(q,q')=\frac{D_{q-\delta_0}-D_{q+\delta_b}}
                                  {2\sqrt{D_q D_{q'}}},\quad
                        f_r=K^r N_\Gamma .
$$
把 $Y$ 按反对称性补全，未涉及的项为零。则对于 $r\ge1$，
$$
     \langle X_F Q_\Gamma(r)\rangle_1
         = B_r=\sum_q \varphi(q)\varphi(q')Y(q,q')
                                  \{f_r(q')-f_r(q)\} .              \tag{7}
$$
具体地，时间步的角核用左角 $\alpha$、右角 $\gamma$，单面元是
$\cos(\alpha_0-\gamma_b)-\cos(\alpha_b-\gamma_0)$。在整数表基上，原卷积矩阵 $D$ 的改动在 $q,q'$ 处恰是
$(D_{q-\delta_0}-D_{q+\delta_b})/2$，反向则取负。左右各去一份 $D^{1/2}$ 即得 $Y$。右侧再传播 $r$ 步得到 $\varphi(q) f_r(q)$，两向合并即为 (7)。这些式子在固定横截面绝对收敛。由首向量方程 $\varphi(q)\le C_{W_0}\sqrt{D_q}$，$D_q$ 有阶乘尾。$d$ 和相邻 Bessel 商至多线性增长，见[Bessel 递推](../xy-cft/mirror/jacobi.md)。$Y$ 亦至多多项式增长，$f_r$ 在 $\pi$ 下各阶矩由平稳性控制。式 (6) 中 $\widehat V$ 的分母按相邻两步联合概率消去后，用 $\|\widehat V\|_\infty<\infty$ 和同一尾界即可。

### 首步的严格正号

仍以 (7) 定义 $B_0$，此时括号为一。它是反对称核与 $N_\Gamma$ 的交换子在首态上取值的一半。用角核写回，得
$$
       B_0=-\frac i2
              \left\langle
                 \sin(\gamma_b-\alpha_0)+\sin(\gamma_0-\alpha_b)
               \right\rangle_1,\qquad
       W_0^2 B_0\longrightarrow F_1(e_1+e_2)>0 .                    \tag{8}
$$
等号中的符号来自 $N_\Gamma(q')-N_\Gamma(q)=1$。极限用 (3)、[有向整数弦的平移不变性和定号](length.md)。这里没有把同一割面上的两份普通角插入直接当作 $Y N_\Gamma$ 的乘积。

每次移动中 $Y(q,q')$ 的符号恰为 $\operatorname{sgn}(q_0+q_b)$，由 $I_{m-1}/I_m$ 关于整数 $m$ 严格递增可见。后一严格性例如由两个 Poisson 序列的一正一反卷积及二阶 Cauchy–Binet 得出，卷积的相邻二阶子式中至少有一项严格正。因此即使总荷为一，(8) 的总正号也不来自每个表的同号。

按 $W_0=r^2$ 取柱，(4)、(7)–(8) 给出
$$
       \lim_{r\to\infty} r\,\frac{B_r}{B_0}
                =\frac{1+\lambda/s}{2\pi F_1(e_1+e_2)}\, L_F .
                                                                    \tag{9}
$$
所需的面元正号等价于在一列无界距离上 $B_r\ge c B_0/r$。对角型在 (6) 只读两种局部强度导数及一份后续净荷。尚需分别控制这两份有号平均。
