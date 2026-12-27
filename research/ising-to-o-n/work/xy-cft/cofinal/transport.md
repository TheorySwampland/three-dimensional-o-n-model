# 从两场的时间传播差直接估计独立态对偶范数

**研究推导，待复核。** 使用[四分之一模图的中央拼合](nuclear.md#把中心竖线送进真实空档)，以下同时容许[真实补片态](../membrane/effect.md#同一枚补片选择)。两份实现记作 $a=0,1$，$0$ 为目标，$1$ 为来源。各自有共同循环分离真空 $\Omega_a$ 的两端代数 $M_a,N_a$。令 $D_a\ge0$ 为各自径向能量，$\alpha_{a,t}=\operatorname{Ad}e^{itD_a}$，用[全部物理荷的热迹](../copy/purity.md#结论)。

取 $B_a\ge0$、$\omega_a(B_a)=1$，$\omega_a$ 为真空态。在各自物理空间中，
$$
        [B_a,M_a]=[B_a,N_a]=0,\qquad
           [B_a M_a,\alpha_{a,t}(N_a)]=0\quad (|t|<r).
$$
最后一项也假定 $M_a$ 与 $\alpha_{a,t}(N_a)$ 对易。可取 $B_a=1$，也可取 $B_a$ 为整份表外控制的有界选择，缩短 $r>0$ 即可。$f_a(X\otimes Y)=\omega_a(B_a X Y)$ 是实际联合态，$g_a$ 是其边缘乘积。要求目标 $B_0\ge c_0>0$。

## 所需的比较

取两份正规保幺完全正映射 $\Phi:M_0\to M_1,\ \Psi:N_0\to N_1$。假设有有界算子
$$
       W_M X\Omega_0=\Phi(X)\Omega_1,\qquad
       W_N Y\Omega_0=\Psi(Y)\Omega_1 .
$$
例如若 $\omega_1\Phi,\omega_1\Psi$ 各自由目标真空固定倍数支配，Schwarz 即可。对 $\Im t>0$ 写
$$
           Z(t)= B_0 e^{itD_0}-
                      W_M^* B_1 e^{itD_1} W_N ,\qquad
           \ell=f_0-f_1\circ(\Phi\otimes\Psi).
$$
设 $d>0$。若在 $|\Re t|<r,\ 0<\Im t<r$ 上有
$$
                   \|Z(t)\|_2\le d\,\exp(C(1+(\Im t)^{-a}))
                         \qquad(a<\infty),                          \tag{1}
$$
下标二指 Hilbert–Schmidt 范数，则
$$
        \boxed{\qquad
           \sup_{X\ne0}\frac{|\ell(X)|}{j_{g_0}(X)}
                                 \le C_{r,C,a,c_0} d .
                \qquad}                                             \tag{2}
$$
$X$ 遍历所有有限张量和。没有在 (1) 要求实轴的无缓冲传播差为 $O(d)$。因此[单向通道判据 (1)](channel.md#条件与结论)的第一项可用两场正虚时间传播差来保证。

## 中央的实时间相合

在目标空间省略下标。对真实 $|t|<r$，有
$$
    \langle X^*\Omega,Z(t)Y\Omega\rangle
          =\langle Z(t)Y^*\Omega,X\Omega\rangle
                           \qquad(X\in M,\ Y\in N).
$$
确实两侧分别展开成两份场的真空值，第一份只用 $B_0X$ 与 $\alpha_{0,t}(Y)$ 的交换，另一份用 $B_1\Phi(X)$ 与 $\alpha_{1,t}(\Psi(Y))$ 的交换及两映射保星。取
$x=J_M X\Omega=\Delta_M^{1/2}X^*\Omega,\ y=Y\Omega$，可改写为
$$
       \langle\Delta_M^{-1/2}x,Z(t)y\rangle
             =\langle x,J_M Z(t)J_N\Delta_N^{1/2} y\rangle .
                                                                    \tag{3}
$$
$x$ 的取值在 $\Delta_M^{-1/2}$ 上是图核心，因 $X\Omega$ 是 $\Delta_M^{1/2}$ 的核心，$J_M$ 把它送到逆次幂。$y$ 同理为 $\Delta_N^{1/2}$ 的核心。由有界性 (3) 延至整个相应图域。
在 $0\le\Re z\le1/2$ 选
$$
          t(z)=-(ir/2)\tan(\lambda(z-1/4)),
              \qquad 0<\lambda<\pi/(2+2a)
$$
（先将 $a$ 增为正数）。中央线的时间全在 $(-r,r)$，左外边和右外边均满足 $0<|\Im t|<r$、$|\Re t|<r$，且 $|\Im t|\ge c_r e^{-2\lambda|\Im z|}$。对两端紧模谱的向量 $x,y$ 考虑
$$
 F_{x,y}(z)=
 \begin{cases}
     \langle \Delta_M^{-\bar z}x,\,
                            Z(t(z))\Delta_N^{-z}y\rangle,
                                          &\Re z\le1/4,\\
     \langle \Delta_M^{1/2-\bar z}x,\,
                    J_M Z(\overline{t(z)})J_N
                                \Delta_N^{1/2-z}y\rangle ,
                                          &\Re z\ge1/4 .
 \end{cases}
$$
在左半和右半各为有界全纯函数，因 (3) 在中央线相合。对任意有限两组正交归一表 $x_i,y_j$，取
$\sum c_{ij}F_{x_i,y_j}$，$\sum |c_{ij}|^2\le1$。在外边按 (1)，其模至多 $d\exp(C' e^{2a\lambda|\Im z|})$。乘以
$\exp(-C''\cos(\pi(z-1/4)))$ 后在两外边均至多 $d$，因为 $2a\lambda<\pi$。全条带有界，故中央点原式的模至多 $C_2 d$。

因此中央点的形式给 Hilbert–Schmidt 范数至多 $C_2 d$ 的算子 $T$。以 $x=\Delta_M^{1/4}X^*\Omega$、$y=\Delta_N^{1/4}Y\Omega$ 测试，截带后用负四分之一次幂的图极限，即有
$$
                \ell(X\otimes Y)=\langle x,T y\rangle .
$$
由[正交表 (3)](channel.md#用一份通道只控一个方向)，得 (2) 在目标真空边缘积上的版本。再由 $g_0\ge c_0^2\,(\omega_0|_M\otimes\omega_0|_N)$ 得所写版本。具体地，把 $X\xi_{g_0}$ 送到真空边缘积的 $X$ 向量，常规希尔伯特范数和模平方根两端均至多乘 $c_0^{-1}$，第二端只需在 $X^*$ 上取一次态支配。按[两端的三线式](filter.md#补片相对熵的对称估计)知四分之一幂也只多这一倍。这一步没有假定 $W_M,W_N$ 同模群交换。

## 一个单带条件

若对某个 $0<\alpha<1$、有限 $C,k$，以及支在 $[n-1,n+2]$ 的任一光滑标量窗 $h$ 有
$$
       \|B_0h(D_0)-W_M^*B_1h(D_1)W_N\|
             \le C d\,e^{C(1+n)^\alpha}
                                 \|h\|_{C^k},\qquad n\ge0,          \tag{4}
$$
则 (1) 成立。
左侧只用算子范数。事实上两份带算子的总秩由[径向热迹 (1)](../copy/purity.md#结论)上盖，至多 $\exp(C(1+n)^{2/3})$。给 $e^{itD}$ 作共同单位带光滑分割，取各带的 Hilbert–Schmidt 范数，有
$$
       \|Z(t)\|_2\le C_r d\sum_{n\ge0}
                      \exp(C'(1+n)^{\alpha'}-n\Im t),\qquad
                      \alpha'=\max(\alpha,2/3).
$$
留出一半的时间指数，其余对 $n$ 取最大值，得到 (1)，可取 $a=\alpha'/(1-\alpha')+1$。

比较两个实现时，可以在每一份上独立选取大盘，放入共同的圆柱时间图。式 (4) 约束的是两侧的输入向量之间经过一段径向谱窗的配对。它允许随能量增长的误差，尚未从裸的 $d_m^\circ$ 证明可在实际局部代数上选择这两份私有通道。
