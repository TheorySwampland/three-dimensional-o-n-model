# 小片间的横向高斯相关和单孔响应

**研究推导，待复核。** [九点小片](saddle.md)在给定磁通下有四个独立扭转变量。本页控制很多小片的退火，并计算一个单位穿面标签给出的极限因子。关键是只估计移位影响到的局部角，不取所有小片权之积的近似真空值。

## 布置和协方差

取自由细点块 $B_k=\{0,\ldots,k-1\}^3$，$k$ 为奇数，$G_k=(D^\mathsf T D)^+$，$P=1-DG_kD^\mathsf T$。写 $a$ 为细格距，$c$ 为 Maxwell 参数，$B$ 为[小片选数 (1)](saddle.md#九点图和参数)。本页取 $c\asymp1/\log k$、$B\asymp\log k$。令 $d$ 为不小于 $c^{-1/4}$ 的最小奇数。每个面向内 $d$ 细步的平面上，放互相分开的 $3\times3$ 原格顶点小片。每片中央原格顶点的两个切向坐标各自满足
$$
       j\equiv(k+d)/2\pmod d,\qquad 3d\le j\le k-3d .
$$
所有顶点均在该平面上。此布置对过中心的坐标反射和立方群不变。不同片间距至少 $d-O(1)$，与原块表面也不相邻。每片有四条穿过其小方格的平行内部对偶边，取相同法向为正。以 $\mathcal C$ 记全部片的边集，按四个一组。取
$$
   \Gamma=P|_{\mathcal C\times\mathcal C},\qquad
   \Gamma_*=\left.(1-DG_{\mathbb Z^3}D^\mathsf T)\right|_{\text{一个片的四边}} .
$$
各片用同一顺序或对应的坐标置换。$\Gamma_*$ 正定。确实每条所取的边都属于一个不接触其余三边的单位对偶方圈，向外侧取一个切向格步即可。用该方圈与该边表配对，即可由横向投影的二范数控制原边表的该坐标。

有分解
$$
   \Gamma=\bigoplus_i \Gamma_i'+\Sigma,\qquad
     \Gamma_i'=\Gamma_{ii}-\delta I,\qquad
     0\preceq\Sigma\preceq 2\delta I,\qquad
       \|\Gamma_i'-\Gamma_*\|\le C d^{-3},\quad \delta=C_0 d^{-3}.
                                                                    \tag{1}
$$
$i$ 指小片，$C_0$ 取一致大常数。特别 $\Gamma,\Gamma_i'$ 均有一致严格正下界。按[自由块二次差核界 (10)](neumann.md#穿面次数和高斯投影的补充界)的推导，投影核的非对角项至多 $C(1+r)^{-3}$。每片到其它片按六个二维网求和，间距至少 $d-O(1)$，得到 $C d^{-3}$ 的绝对行和。单片的四边与全格投影相比，最近反射像也在 $d$ 量级之外，周期误差为 $O(k^{-3})$。这证明 (1)。

## 先在每片上卷积

取 $Z\sim\mathcal N(0,\Gamma)$，令
$$
  \mathcal R(x)=
      \frac{E\prod_i W_{a,\tau}(\sqrt c(Z_i+x_i))}
           {E\prod_i W_{a,\tau}(\sqrt c Z_i)},\qquad
  F_i(x)=\frac{E W_{a,\tau}(\sqrt c(Z_i'+x))}
                 {E W_{a,\tau}(\sqrt c Z_i')},
               \quad Z_i'\sim\mathcal N(0,\Gamma_i').
$$
$q$ 为净荷表时，块内最小流 $-DG_kq$ 在 $\mathcal C$ 上除以 $\sqrt c$，就是这里要代入的 $x$。$W$ 非负、Fourier 系数非负，故 $\mathcal R,F_i$ 及 $F=\prod_i F_i$ 都是实正、至多一的特征函数。平移高斯密度，利用零移位加权律的反号对称性和 $\cosh\ge1$，得
$$
    \mathcal R(x),\ F(x)\ge e^{-C\|x\|_2^2},\qquad
      |\mathcal R(x)-\mathcal R(y)|+|F(x)-F(y)|\le C'\|x-y\|_2 .
                                                                    \tag{2}
$$
第二式只需对相应单位模随机角色用 Cauchy–Schwarz 及第一式。常数不含片数或 $a$ 的负幂。

若 $x$ 只支于 $m$ 片，无需限制各坐标大小，有
$$
                  |\mathcal R(x)-F(x)|\le C m\sqrt\delta .            \tag{3}
$$
令 $U\sim\mathcal N(0,\Sigma)$，按 $\prod_i F_i(U_i)$ 倾斜后归一的律为 $\nu$。则
$$
       \mathcal R(x)=E_\nu\prod_{i\in S}
                             \frac{F_i(U_i+x_i)}{F_i(U_i)},\qquad
                     |S|=m .
$$
$\nu$ 对任意线性源有 $E_\nu e^{v\cdot U}\le e^{v\cdot\Sigma v/2}$。将正 Fourier 展开逐项积分，额外的平移相位取模即可。故 $E_\nu\|U_S\|^2\le8\delta m$，也有
$$
       E_\nu e^{C\|U_S\|^2}\le(1-4C\delta)^{-2m}
$$
由另引标准高斯作线性源得到。可设 $m\sqrt\delta\le1$，否则 (3) 平凡。用 (2) 先去掉分母，代价至多 $C' m\delta$。再逐项用 $F_i\le1$ 及 (2) 的一致 Lipschitz 界，代价至多 $C m\sqrt\delta$，即得 (3)。

## 穿流标签的分离

对块边界细点 $u$ 令
$$
          b_u=-(DG_k\delta_u)|_{\mathcal C}/\sqrt c ,\qquad
          r_u(j)=F(jb_u).
$$
每个 $r_u$ 都是整数参数上的正实特征函数。由[梯度核界 (6)](plaquette.md#一块中的多个穿面标签)，$\sqrt c\asymp d^{-2}$，故
$$
   \|b_u\|_2\le C,\qquad
   \|\mathbf1_{\{\operatorname{dist}(i,u)>J d\}} b_u\|_2\le C/J
                   \quad(J\ge2).                                   \tag{4}
$$
这里 $i$ 的位置用小片中心。每个距离 $r\ge d$ 的倍增环带有 $O((r/d)^2)$ 片，每个坐标至多 $C d^2/r^2$。若 $u$ 是块中心半径 $\sqrt k$ 的取样点，则直接给 $\|b_u\|_2\le C d/k$。

令 $J=\lfloor d^{1/4}\rfloor$。穿面整数在本块按净流出记作 $l_p$，端点为 $u_p$，$T=\sum|l_p|$。在块中央取至多固定 $b$ 个单位细荷 $Q$，令 $x_Q=\sum_u Q(u)b_u$。则在任意带荷正测度 $\mu$ 下，若总质量至多一、有[指定标签第一因子 (5)](neumann.md#把同块协方差改成对角)和[穿面次数矩 (9)](neumann.md#穿面次数和高斯投影的补充界)，有
$$
 \begin{aligned}
    &\mu\left|\mathcal R\Big(x_Q-\sum_p l_p b_{u_p}\Big)
                      -\prod_p r_{u_p}(l_p)\right|\\
    &\qquad\le C_b\left(d^{-1/4}+k^2(Jd)^2 z^2\right),
                         \qquad z=e^{-1/(2c)}.                     \tag{5}
 \end{aligned}
$$
确实，若两条不同非零标签在块内距离至多 $4Jd$，事件质量至多 $C k^2(Jd)^2 z^2$，直接删边求和。其余情况下先由 (2)–(4) 去中央荷并将每个 $b_u$ 截到 $Jd$，费用至多 $C_b(d/k+T/J)$。这些支撑互不相交，至多包含 $C J^2 T$ 片。用 (3)，$F$ 因支撑分离而分解成各项，$F$ 的反号对称性处理流向，再以相同代价恢复截断。最后 $J^2\sqrt\delta=O(d^{-1})$，用 $T$ 的矩界即得。真空下两个乘子都至少为 $e^{-C T^2}$，同样由 (2)–(4) 得到。

## 从离散梯度到半空间剖面

记 $\rho_\tau=\rho_{\tau,\Gamma_*}$ 见[小片归一比例 (5)](saddle.md#高斯平均后的两项)。对 $w\in\mathbb R^2$ 置
$$
      b(w)=\frac{\mathbf1_4}{2\pi(1+|w|^2)^{3/2}},\qquad
      r_\tau(\xi)=\prod_{v\in\mathbb Z^2}\rho_\tau(b(v-\xi)),\qquad
      \mathcal A(\tau)=\int_{[0,1]^2} r_\tau(\xi)^2\,d\xi .           \tag{6}
$$
小片的四个平行边均按同一法向定向。符号反向不会改变 $\rho_\tau$。由光滑性、反号对称、$\rho_\tau(0)=1$ 和 $\rho_\tau>0$，对数和在 $\xi,\tau$ 的紧集连同固定阶导数绝对一致收敛。$r_\tau$ 为周期函数，依据[严格比较 (6)](saddle.md#高斯平均后的两项)，
$$
             0<\mathcal A(\tau)<1,\qquad \mathcal A'(\tau)>0 .
                                                                    \tag{7}
$$

若 $u$ 位于一面上，离各棱至少 $2s$，$s=k^\alpha$，固定 $0<\alpha<1$，以 $\xi$ 记该对偶点切向位置相对于片网的余类，即原格单位下的切向坐标减 $(k+d)/2$ 后除以 $d$ 再模一，则
$$
                         r_u(1)=r_\tau(\xi)+O(d^{-1/4}).            \tag{8}
$$
两侧块在同一界面的余类彼此对齐。

为证 (8)，先由 (4) 及 (2) 将 $F$ 中片限制到距 $u$ 至多 $J d$，至多 $C J^2$ 片。此时只有同面平行的小片。对有界 $x$，由[单片两段极限 (4)](saddle.md#高斯平均后的两项)，
$$
                  F_i(x)=\rho_\tau(x)+O(d^{-2}).
$$
这里 $\sqrt c+B^{-1/2}=O(d^{-2})$，且 (1) 的协方差误差更小，极限高斯表达式对协方差在正定紧集内光滑。

剩下要确定 $b_u$ 的位置常数。全格有
$$
    G_{\mathbb Z^3}(n+e_i)-G_{\mathbb Z^3}(n)
                  =-\frac{n_i}{4\pi |n|^3}+O((1+|n|)^{-3})
                       \qquad (n\ne0).
$$
这是因为在动量零点的光滑截断 $\chi$ 下，
$$
   \frac{e^{ip_i}-1}{2\sum_j(1-\cos p_j)}
                     -\chi(p)\frac{ip_i}{|p|^2}
$$
在零点外光滑，$m$ 阶导数为 $O_m(|p|^{-m})$。在半径 $\lambda$ 的倍减环带上分部积分四次，逆变换至多 $C\lambda^3(1+\lambda|n|)^{-4}$，求和即余项。主项为 $1/(4\pi|x|)$ 的导数与 $\chi$ 逆变换的卷积，后者为总质量一的快速衰减函数。该基本解的常数亦可由 $1/|p|^2=\int_0^\infty e^{-t|p|^2}dt$ 确定。

在本面取半空间的两个反射极点。小片位置相对于它们的法向距离都为 $d+O(1)$，切向位移为 $d(v-\xi)+O(1)$，$v\in\mathbb Z^2$。由[梯度核的周期与反射估计](plaquette.md#一块中的多个穿面标签)，其它反射像及周期误差合计 $O(s^{-2})$。所以除以 $\sqrt c$，用 $1/(d^2\sqrt c)=1+O(d^{-1})$，得到四个坐标均等于 (6) 的对应值或其同一个相反数，误差至多 $C(d^{-1}+d^2/s^2)$。逐项利用光滑性及因子至多一，总代价至多 $C J^2/d$。在极限乘积中，半径 $J$ 外的尾部由 $1-\rho_\tau(x)=O(|x|^2)$ 控制，至多 $C J^{-4}$。连同开始的 $C/J$ 得 (8)。
