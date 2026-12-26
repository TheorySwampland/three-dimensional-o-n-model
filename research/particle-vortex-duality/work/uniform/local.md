# 只用三个局部插入恢复原格小时间的荷跃变

**研究推导，待复核。** 沿[原 Maxwell 的对偶角表示](dual.md)，要求坐标及面对角反射。真空与两枚空间分离的单点单极足以做后面的谱上界。本页只证明这种矩阵元的局部荷式，避开对无穷横截面任意外向量的棋盘估计，也不使用有限盒压强余项。

## 记号

格步作为长度单位。令 $L$ 为大尺度，$A=Z_x^q$、$B_0=Z_y^{-q}$ 是时间零乘子，$q$ 固定，$|x-y|_\infty\ge d_0 L$。实光滑紧支水平切口 $\chi$ 按 $\chi(u/L)$ 取格值，在 $x,y$ 附近分别恒为 $\gamma_1,\gamma_2$，两点离切口梯度支撑至少 $d_0 L$。常数允许依赖固定几何。$B=B_\chi$ 表跨层角流，$C=C_\chi$ 表空间角流，$D$ 为[同层 (6)](dual.md#同层的精确-ward-式)的反对称型。取固定实偶 $\phi\in C_c^\infty(-1,1)$，在零附近为一。以 $\mathscr U_t(V)=e^{itH}PVP e^{-itH}$ 表有限能量空间内的演化，$\ker T$ 上补零。定义自伴荷
$$
         Q=\phi(\operatorname{ad}_H)\big(-iP_2 D P_2\big).
$$
即按 $\phi(\omega)=\int k_\phi(s)e^{is\omega}ds$ 以 $k_\phi$ 积分实时间平移，$\omega$ 为左能量减右能量。$\|Q\|\le C_\chi L$，用[一步板范数](dual.md#一步隔开的无界读数)。实时间的真空能量为零。

若 $a_b=(\log L)^{-2}$，用标准差 $a_b$ 的归一高斯密度 $\rho_{a_b}$ 作
$$
               V^\circ=\int\rho_{a_b}(u)\,\mathscr U_{Lu}(V)\,du .
$$
存在 $d_1>0$ 使 $|t|\le d_1$ 时
$$
   \boxed{\quad
      \langle\Omega,[\mathscr U_{Lt}(Q),A^\circ B_0^\circ]\Omega\rangle
           = q(\gamma_1-\gamma_2)
                 \langle\Omega,A^\circ B_0^\circ\Omega\rangle
                       +O(L^{-\infty}).
     \quad}                                                        \tag{1}
$$
误差为任意负幂，各常数对模型参数及镜面条件相同的各层一致。

## 一端真空的能差乘子

取足够小的固定 $\lambda_0>0$，以下右端向量 $\Psi$ 先限在 $P_{\lambda_0}$。按[原格能差公式](../thermal/discrete.md#只剩远处的梯度流)，在 $\Omega$ 与 $A\Psi$ 之间，或 $A^*\Omega$ 与 $\Psi$ 之间，有
$$
        \mathscr U_\tau(Q)+iD
              =m_\tau(\operatorname{ad}_H)C,\qquad
        m_\tau(\omega)=\tfrac i2
                (e^{i\tau\omega}\phi(\omega)-1)\coth(\omega/2).
                                                               \tag{2}
$$
该式按其中一个外端在 $P_{\lambda_0}$ 理解；$D$ 用 (6) 的相应单侧表达。在两个能量相同时用可去值，直接由 $TB-BT=T C T$ 给出该式，不需在连续谱对角作除法。右端为无限能量时 $m_\tau(-\infty)=i/2$，左端为无限能量时 $m_\tau(+\infty)=-i/2$，恰与 $D$ 的单侧 $C/2$、$-C/2$ 项一致。$B$ 的相应交叉块为零。这保留了 (7) 中可能的无限能量中间项。

为明确双谱运算，设 $x=e^{-E_{\rm left}},y=e^{-E_{\rm right}}$。若 $C$ 的右端限在能量 $\le\lambda_0$，在 $0\le x\le1,\ e^{-\lambda_0}\le y\le1$ 上，对乘子 $f(x,y)$ 作
$$
   f(x,y)=f(x,e^{-\lambda_0})
                  +\int_{e^{-\lambda_0}}^1
                       \mathbf1_{\{y\ge u\}}\partial_u f(x,u)\,du .
$$
这样就分解成左谱函数、$C P_{\lambda_0}$ 与右投影，范数至多 $C\|f\|_{C^1}\|C P_{\lambda_0}\|$。左端受限时交换坐标。以此先在任意有限的另一端能带用谱乘法的常规近似，再送至无穷并加入零转移块，(2) 成立。对 $|\tau|\le L$，乘子的这些范数至多多项式增长。用[角流单侧尾 (4)](dual.md#一步隔开的无界读数)后，可将各空间 $Y_e$ 换成 $Y_e^{[L]}$，误差小于任意负幂。

## 两个次序的多项式

现在只取
$$
      \Psi=g_s(T)B_0\Omega,\qquad
      g_s(x)=\zeta(-\log x)e^{-is\log x},\quad g_s(0)=0,
$$
其中 $\zeta$ 为实偶光滑、支在 $(-\lambda_0,\lambda_0)$、零附近为一的固定函数。取 $|\tau|,|s|\le d_2 L$，$d_2$ 足够小。对 (2) 的 $C$ 先逐项取一个截断空间乘子 $V=Y_e^{[L]}$。需比较
$$
  \langle\Omega,V p_\tau(T) A g_s(T)B_0\Omega\rangle
       \quad\text{与}\quad
  \langle\Omega,A\, f_{\tau,s}(T_{\rm left},T_{\rm right})[V]\,
                                                  B_0\Omega\rangle ,
                                                               \tag{3}
$$
其中
$$
          p_\tau(x)=m_\tau(\log x),\qquad
          f_{\tau,s}(x,y)=m_\tau(\log(y/x))g_s(y).
$$
$x=0$ 或 $y=0$ 时用上述连续值。方括号表示将 $x,y$ 的幂分别在 $V$ 左右以 $T$ 实现。由于 $g_s$ 已乘入，第二项可用整个 $[0,1]^2$ 的 $C^1$ 误差作双谱上控，所用 $\|V\|\le L$。

令 $l=\lfloor\kappa L\rfloor$，$\kappa$ 为充分小的固定常数。上述三个函数各有多项式逼近，逐变量次数至多 $C l$，幂基系数绝对和至多 $C_1^l$，$C^1$ 误差小于 $L$ 的任意负幂。在一点或 $(1,1)$ 的 Taylor 级数至总阶 $\lfloor c_1l\rfloor$ 精确相同。这里先取 $c_1$ 足够小，再使 $d_2/\kappa$ 足够小。

给出二元版本的说明。$g_s(y)$ 在 $y=0$ 邻域恒零。$y$ 离零时，$x$ 充分小后 $\phi(\log(y/x))=0$，余下双曲因子为有理函数。$x,y$ 均离零时以光滑分割处理；对角邻域以
$$
       (e^{i\tau\omega}-1)/\omega
                    =i\tau\int_0^1 e^{ia\tau\omega}\,da
$$
分出振荡相位。故在 $x=(1+\cos u)/2,\ y=(1+\cos v)/2$ 上可逐坐标作 Fourier 截断至 $l$，任一高频坐标的非驻相分部积分给任意幂精度。对余下振荡相位的固定阶导数只付固定多项式，两个变量都超出时也可直接按频率较大的一轴分部。按 Chebyshev 多项式在原变量恢复即有一次导数精度及系数和。局部解析芽在 $(1,1)$ 固定小双盘上的模至多 $C(1+|\tau|)e^{C(|\tau|+|s|)}$。取总阶 $\lfloor c_1l\rfloor$ 的 Taylor 多项式，用[一元精确拼接](../../../ising-to-o-n/work/ising-iii/cutoff.md#兼顾全谱误差及低能-taylor-系数的多项式)中的两个修正二项截断之积作其权。任一坐标离开小盘，乘子已指数小；两坐标都在小盘内，Taylor 余项指数小。两截断均在一处匹配常数一到所需阶数。选择常数如上即可，一元证明相同。

## 同一张解析图上的消去

在 (3) 代入这些多项式。第一式的切口幂 $x^k y^j$ 指欧氏时间位置
$$
          V(-k),\quad A(0),\quad B_0(j),
$$
第二式同一幂指 $A(0),V(k),B_0(k+j)$。任一时间重合处均是不同位置的同层乘子。三枚插入空间相距至少 $d_0 L-O(1)$，因此由[分离解析多项式](dual.md#反射空间)，在所有这些整点上两式都可换成同一份有界解析图的数值，代价 $C L e^{-cL}$ 每项。再截到总阶 $\lfloor c_1l\rfloor$ 的 Taylor 多项式，误差至多 $C L(C' l/L)^{\lfloor c_1l\rfloor+1}$。两种误差乘上 $C_1^{O(l)}$ 后仍指数小，只须取 $\kappa$ 充分小。

在这份 Taylor 多项式上，用 $\partial_V,\partial_0$ 表前述 $V,B_0$ 欧氏时间变量的偏导。第一式的乘子为
$$
       p_\tau(e^{-\partial_V})g_s(e^{\partial_0})
                       =m_\tau(-\partial_V)g_s(e^{\partial_0}).
$$
第二式为 $f_{\tau,s}(e^{\partial_V+\partial_0},e^{\partial_0})$，恰与之相等。这里用的是幂零微分算子及一处精确 Taylor 匹配。故 (3) 两式之差为 $O(L^{-\infty})$。再按 $D_\perp\chi$ 把空间键求回，系数绝对和至多 $C L$。由 (2) 与[精确同层跃变 (7)](dual.md#同层的精确-ward-式)得到
$$
         \langle\Omega,([\mathscr U_\tau(Q),A]-q\gamma_1 A)
                                     g_s(T)B_0\Omega\rangle
                                        =O(L^{-\infty}).           \tag{4}
$$

## 回到两片平滑

在 $\langle\Omega,[\mathscr U_{Lt}(Q),A^\circ]B_0^\circ\Omega\rangle$ 展开两份高斯。将 $A$ 的时间移回零，右端成为 $e^{iL(u_B-u_A)H}P B_0\Omega$。可加入 $\zeta(H)$，因为 $u_B$ 的高斯积分在其补集上至多 $e^{-c(L a_b)^2}$；若先限制其积分区间，代价至多再加高斯尾。无限能量中间投影在这里可去掉，因 $Q=PQP$ 且右端已在 $P$ 内。把 $|u_A|,|u_B|$ 限在 $d_2/8$ 内，误差超幂小。取 $|t|\le d_2/4$，正好可用 (4)。另一半交换子取伴随，再用 $B_0^*,A^*$ 代替 $A,B_0$，所得号为 $-q\gamma_2$。两项相加即证 (1)。
