# 按指定弱端或普通直配抽路的指数代价

**有限图推导，待复核。** 延续[整数荷试验](source.md)，取两端 $u,v$，$h=u+v$，均是非负场。以 $T=K_h(u,v)$ 表角曲率。这里允许指定从一点到某枚极弱端的真实横向路，或在任意正场背景上指定普通点间的**直接**配对。[抽去贯穿的角压强损失](../../../ising-to-o-n/work/xy-cft/arm/angle.md)是另一种选择。还可把各项角压强的指数界转回曲率本身。

令 $F(c)$ 为两端夹角余弦 $c$ 时的配分，定义
$$
    H(t)=\log\frac{F(1)}{F(1-t)},\qquad
    d(t)=H(t)-H^p(t),\qquad D=T-T^p,\qquad 0\le t\le1.
$$
$p$ 是抽路后的余振幅。$d(t),D$ 逐份非负，$d'(0)=D$，由[相位单调性](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)。

## 给一枚真实终点

固定 $x$，写 $\pi_a=K_h(x,a)/m_x$，$a=u,v$，假设分母正。将 $x\to a$ 的真实横向场路按其当前质量归一，期望记 $\mathbb E_a$。则 $0\le t<1$ 时
$$
 \boxed{\quad
   \mathbb E_v[e^{d(t)}-1]\le
                  t\min\left\{\frac{\pi_u}{\pi_v},\frac1{1-t}\right\},
   \qquad
         \mathbb E_v D\le\pi_u .
 \quad}                                                              \tag{1}
$$
这里 $\pi_v>0$ 即可，两端可互换，不指定终点时有
$$
              \mathbb E_x e^{d(t)}\le (1-t/2)^{-1/2}.
$$
尤其一侧响应可任意弱，这不改变指定该侧后在 $t=1/2$ 的一致指数界。

的确，取 $P=x$，$\theta=\arccos(1-t)$。由[有荷模长支配](../../../ising-to-o-n/work/xy-cft/charge/domination.md#模长协方差及整值读数)及[按标签分开的相位式](source.md#标签间的损失)，有
$$
              \left|A_u+e^{\mathrm i\theta} A_v\right|\le1,
                 \qquad A_a=\pi_a\mathbb E_a e^{d(t)}\ge\pi_a .
$$
取方向 $e^{\mathrm i\theta},1,e^{\mathrm i\theta/2}$ 上的投影，依次得前式两项及不指定时的界。曲率界用[一腿的均值 (5)](source.md#标签间的损失)并丢去 $u$ 的非负损失。

## 给普通直配

取 $G=\langle z_x\bar z_y\rangle_h$、$M=\langle z_x z_y\rangle_h$、$K=K_h(x,y)$，故 $G=2K+M$。按 $x\to y$ 的横向实际路以 $K>0$ 归一，记 $\mathbb E_{xy}$。有
$$
 \boxed{\qquad
       \mathbb E_{xy}[e^{d(t)}-1]\le t\frac M{2K}
                  \quad(0\le t\le1),\qquad
               \mathbb E_{xy}D\le\frac M{2K} .
 \qquad}                                                             \tag{2}
$$
可把 $M$ 换成较小的量，即 $x-y$ 配对中两腿接到不同场组的质量。

事实上对 $P=x-y$，两复腿直配占 $2K/G$，按实际步列和时间读取的条件分布就是上述普通直配。其余 $M/G$ 的两腿各接到一枚场端，$B_v\in\{-1,0,1\}$。故
$$
    1\ge \mathbb E_P[e^{d(t)}\cos(\theta B_v)]
       \ge \frac{2K}G\,\mathbb E_{xy}e^{d(t)}
                    +\frac MG-t\,\Pr_P\{B_v\ne0\}.
$$
余项只用了 $d(t)\ge0$ 及 $\cos\theta\ge0$。这也允许 $x=y$，此时两复腿抵消于整数荷表中，但直配要求仍在，保留的路是含该点的实际回路。

例如[有限标准柱](collar.md#结论)在非零全格距磁极限下，$x,y$ 在中央半径 $R$ 的中面上，相距 $r\le s$，同点取 $r=1$。则
$$
                 \frac M{2K}\lesssim b_s/b_r.
$$
用[同面点裂 (4)](same.md#在同一张平面上点裂)得 $M\lesssim b_s/d_r$，$d_r=b_r/g_r$。而 $2K=G-M\ge c g_r-w^2$，由[留盒 (1)](collar.md#结论)及 $M\le w^2$。取定义 $s$ 的 $\epsilon_0$ 足够小即可。按任一预先给定点对取真实路时，角压强按**二荷比**支付。若已先做别的抽路，仍有 (2)，但其中的 $K$ 是剩余图的实际值。

## 允许连续决定下一步

对原图反复实行下列任一步骤。每次只看已抽取的资料，在当前图上选择权表或起点、终点，再按当前正质量归一。两组场的划分始终保持，未把某一小部分终端单独变成第三角。对 $0\le t\le1/2$，以下 $b$ 都能使该步条件期望满足 $\mathbb E[\exp d(t)\mid\text{已读}]\le e^{bt}$。

* 一条 $x\to v$ 的路可取 $\min\{\pi_u/\pi_v,2\}$。
* 一条 $x\to h$ 的路可取 $1/2$。
* 一条 $x\to y$ 的直配路可取 $M/(2K)$。
* 在当前图的真实配对中按互异贯穿的有序选择数取 $k$ 条，可取 $k$。这里使用[下降阶乘抽法 (2)](../../../ising-to-o-n/work/xy-cft/arm/angle.md#指数尾与均值)。

若按已用额度及当前资料决定何时停，且累计的 $b$ 至多确定数 $B$，则对原图到最终余图的总损失有
$$
                    \mathbb E e^{d(t)}\le e^{Bt}.
$$
这由逐步条件化获得，允许有限随机步数，先加确定的步数上限再用 Fatou 即可。均值亦有 $\mathbb E D\le B$。

## 角曲率的尾部

对上一节的任意顺序试验有绝对常数 $c,C>0$，使
$$
 \boxed{\qquad
     \Pr\{D\ge a\}
           \le C\exp\left(CB-\frac{c a}{\log^2(2+T/a)}\right)
                     \qquad (0<a\le T).
 \qquad}                                                             \tag{3}
$$
例如 $B$ 固定时，$D\ge T^\delta$ 的概率对任意固定 $0<\delta<1$ 比 $T$ 的任意负幂都小。此结论用的是原角曲率的数量级，未将 $T$ 换成原图体积。

由[两端零点乘积 (3)](../../../ising-to-o-n/work/lee/phase/angle.md#相对转角的零点)，在 $0\le t\le1/2$ 有
$$
       H(t)=\sum_{j\ge1} c_j t^j,\qquad
                     0\le c_j\le T\,2^{1-j}/j .
$$
直接对有限乘积展开再取极限即可。余图同样，因 $T^p\le T$，将 $d(t)$ 截为 $n$ 次多项式 $Q_n(t)$ 后误差至多 $C_1 T4^{-n}$，且 $Q_n'(0)=D$。由区间上多项式的 Markov 导数不等式，
$$
             \sup_{[0,1/2]} |Q_n'|
                    \le4 n^2\sup_{[0,1/2]}|Q_n| .
$$
取 $n=\lceil C_2\log(2+T/a)\rceil$，$C_2$ 足够大，使误差至多 $a/(100 n^2)$。在 $D\ge a$ 上，$Q_n$ 的最大绝对值至少 $a/(4n^2)$，因 $d\ge0$，最大绝对值取在正峰。在间距至多 $1/(32 n^2)$ 的确定等距网上，至少一点有 $d(t)\ge a/(8n^2)$。由指数矩及并界得 $C n^2\exp(B/2-a/(8n^2))$。

可用一次插值去掉网点数。取 $s_j=(1-\cos(j\pi/n))/4$，$0\le j\le n$，$L_j$ 为关于这些点的 Lagrange 基函数。直接用节点多项式 $(1-x^2)U_{n-1}(x)$ 在 $x=1-4t$ 下的导数，$U_{n-1}(\cos z)=\sin(nz)/\sin z$，得 $|L_j'(0)|\le 8/(1-\cos(j\pi/n))\le C_3 n^2/j^2$ 对 $j\ge1$ 成立。因 $Q_n(0)=0$，
$$
       D\le C_3 n^2\sum_{j=1}^n j^{-2}d(s_j)
                                 +C_4 n^2 T4^{-n}.
$$
再增大 $C_2$ 使末项至多 $a/2$，在权 $j^{-2}/\sum_{i=1}^n i^{-2}$ 上应用 Jensen，并用 $\mathbb E e^{d(s_j)}\le e^{B/2}$，即得 (3)。
