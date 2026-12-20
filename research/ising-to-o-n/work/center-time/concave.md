# 固定层边缘下的实时间凹延拓

取[真实层边缘的变分原理](../center-kernel/action.md)中的物理转移 $T$，以下按首值归一。取有限球面自由横层，单点先验的乘积记为 $\sigma$。记 $H=-\log T$。对相对于 $\sigma$ 有严格正连续密度的概率 $p$，也用 $p$ 表示密度，$\operatorname{Ent}(p)=\int p\log p\,d\sigma$。$V_{T^n}(p)$ 表示用核 $T^n$ 的自耦合代价，$n$ 为正整数。以下构造一个实参数的凹函数，其在正整数处等于这些代价，在相应的真实中心段上有同一条切线斜率。推导待复核。

## 联合凸性

对实 $t\ge0$ 及实连续 $u$，置
$$
      L(t,u)=\log\|T^{t/2} M_{e^u}\|_{L^\infty(\sigma)\to L^2(\sigma)},
 \qquad
      W_p(t)=\sup_u\{2p(u)-2L(t,u)\}-\operatorname{Ent}(p),
$$
其中 $M$ 表示乘法。则
$$
 \boxed{\quad W_p\ \text{非减且凹},\qquad W_p(0)=0,\qquad
                      W_p(n)=V_{T^n}(p)\quad(n=1,2,\ldots).\quad}    \tag{1}
$$
这个延拓不要求非整数次幂保持函数的逐点正性。

事实上 $L$ 对 $(t,u)$ 联合凸。在 $0\le\Re z\le1$ 取两组参数的仿射插值 $t(z),u(z)$，对
$T^{t(z)/2}M_{\exp u(z)}$
用三线定理。两个端面上由 $T$ 的虚次幂在二阶空间的酉性与纯虚指数乘子在一致范数的等距性，得到各自准确的算子范数。可先在两个输入间标量配对，实部为零的时间取强连续边界值。$L$ 又随 $t$ 非增。于是对联合凹函数取 $u$ 上的上确界，得 $W_p$ 非减且凹。联合性在此必要，例如直接将两份接近极大的 $u$ 做相同的凸组合即可证明凹性。

在 $t=0$ 由 $\|e^u\|_2$ 的熵变分得 $W_p(0)=0$。在 $t=n$ 时由逐点正核，
$$
             2L(n,u)=\log\langle e^u,T^n e^u\rangle .
$$
对该核取[自耦合的配平密度](../center-kernel/action.md#一配平和单层代价) $a>0$，即 $a\, T^n a=p$。取 $u=\log a$ 达到上确界，因为此时 $L(n,u)=0$，关于 $u$ 的导数为 $p$。故 $W_p(n)=2p(\log a)-\operatorname{Ent}(p)=V_{T^n}(p)$。结合单调性，所有实 $t$ 的值均有限。对任意正整数 $n$ 还有
$$
            p\left(\log\frac{g}{T^n g}\right)\le W_p(n)
                      \qquad(g>0\ \text{连续}).                    \tag{2}
$$
确实用核 $T^n$ 的最优自耦合与从 $p$ 出发、条件核为 $T^n(x,y)g(y)/(T^n g)(x)$ 的联合律比较，二者的相对熵就是右边减左边。

## 真实端点和共同斜率

令 $b$ 为自由端，$Z=\langle b,T^{2L}b\rangle$。定义
$$
    a_j=T^{L-j}b/\sqrt Z,\qquad d_j=T^{L+j}b/\sqrt Z,\qquad
    p_j=a_j d_j,\qquad \psi=a_0=d_0,\qquad E=\langle\psi,H\psi\rangle .
$$
为与时间变量区分，以下用 $V_j=V_T(p_j)$，$R_j$ 为[从中心到第 $j$ 层的平均代价](../center-kernel/alternate.md#交替的两个层空间)。由于 $T^{2j}a_j=d_j$，原中段本身实现自耦合的最小值，有
$$
 \boxed{\qquad
    W_{p_j}(2j)=2j R_j=p_j(\log(a_j/d_j)),\qquad
    W_{p_j}'(2j)=E\qquad (1\le j\le L).
 \qquad}                                                            \tag{3}
$$
导数证明见下一节。它也可从 $L$ 的支撑平面读出。在 $(2j,\log a_j)$ 处，关于 $u$ 的导数为 $p_j$，关于 $t$ 的导数为 $-E/2$。代回上确界便得对所有 $t\ge0$ 的切线界
$$
                   W_{p_j}(t)\le 2jR_j+(t-2j)E.                    \tag{4}
$$

在第零层还有 $V_0\le E$。事实上对任意正连续函数 $g$，有 $T\preceq M_{Tg/g}$。二次型差是用 $T(x,y)g(x)g(y)/2$ 对测试向量除以 $g$ 后的两点差模方积分。由对数的算子单调性，$H\succeq M_{\log(g/Tg)}$，可先两边同加正标量再取极限。取 $g$ 为 $p_0$ 在一步下的配平密度，以 $\psi$ 作测试即得。由此及凹性，
$$
 \boxed{\qquad
       V_0\le E\le R_j,\qquad
       t R_j\le W_{p_j}(t)\le
             \min\{t V_j,\ 2jR_j+(t-2j)E\}\quad(1\le t\le2j).
 \qquad}                                                            \tag{5}
$$
特别 $W_{p_j}(2k)/2\ge k R_j$ 对所有整数 $1\le k\le j$ 一致，去掉了[分段拼接](../center-kernel/window.md#一从一个给定的实层出发)中不整除时的余项。

## 整数点处的二阶导数

给出局部导数细节。只在本节固定有限球面层，不要求复邻域与各个范数界对体积一致。$T^z$ 的核在 $\Re z>0$ 关于 $z$ 解析，取值于连续核。为说明这点，$T$ 的核光滑，故将二阶函数送入所有固定阶 Sobolev 空间。在球谐张量积上截断到总次数 $m$，秩至多为 $m$ 的固定次幂，而对 $T$ 的算子范数近似误差按任意次幂衰减。所以本征值 $\lambda_i$ 按任意次幂衰减。归一化本征函数由本征方程在任意固定 Sobolev 阶有 $C_s/\lambda_i$ 上界。将任意高阶和二阶范数插值，再用 Sobolev 嵌入，一致范数至多 $C_\epsilon\lambda_i^{-\epsilon}$。从而核的谱级数在上述开半平面内局部一致绝对收敛。这些估计在固定横层上也可直接由对应次数的球谐维数界得到。

于是每个正整数 $n$ 的一小段实邻域内，$T^t$ 仍有逐点严格正核。记 $a=a(t)$ 为 $a\,T^t a=p$ 的配平密度。令
$$
              \phi=T^{t/2}a,\qquad
              M f=T^{t/2}(a f),\qquad M:L^2(p)\to L^2(\sigma).
$$
有 $M1=\phi$，$P=M^*M$ 为以 $p$ 为不变律的可逆 Markov 算子，同时算子半正定，故 $M$ 为收缩。$a$ 光滑依赖 $t$，因为方程写成 $\log a+\log(T^t a)=\log p$，关于 $\log a$ 的导数为 $I+P$。$P$ 在连续函数上紧，非零本征值一定也出现在 $L^2(p)$ 中，故 $I+P$ 可逆，隐函数定理适用。特别 $M$ 是此节的一个算子，不是配分的斜率常数。

置 $c=\partial_t\log a$。对方程求导给
$$
         (I+M^*M)c=M^* H\phi,\qquad
         W_p'(t)=2p(c)=\langle\phi,H\phi\rangle.
$$
在 (3) 中 $t=2j$ 时 $\phi=\psi$，这就得到共同斜率。又有
$$
           \partial_t\phi=M c-\tfrac12 H\phi
                  =-\tfrac12\frac{I-MM^*}{I+MM^*}H\phi .
$$
故
$$
    \boxed{\qquad
          -W_p''(t)=
          \left\langle H\phi,\frac{I-MM^*}{I+MM^*} H\phi\right\rangle
                        \ge0 .
    \qquad}                                                         \tag{6}
$$
用 $P$ 的收缩性即可，也与全局凹性相容。此处只在整数的实邻域内使用逐点严格正性。

## 随层距单调的曲率

取 $p=p_j,t=2j$，令 $M_j$ 表示上述 $M$，并在 $j=0$ 时置 $M_0 f=\psi f$。在实际柱中，$M_j f$ 除以 $\psi$ 恰是给定中心层后对第 $j$ 层 $f$ 的条件期望。因此 $M_{j+1}=M_j A_j$，$A_j$ 是从第 $j+1$ 层到第 $j$ 层的条件期望收缩。由 $M_j M_j^*$ 随 $j$ 不增和 (6)，
$$
 \begin{aligned}
       0&\le -W_{p_1}''(2)\le -W_{p_2}''(4)\le\cdots\le -W_{p_L}''(2L)
                        \le \|(H-E)\psi\|_2^2,\\
 \tfrac12\mathbb E\operatorname{Var}(h(X_0)\mid X_j)
      &\le -W_{p_j}''(2j)
       \le\mathbb E\operatorname{Var}(h(X_0)\mid X_j),
                  \qquad h=H\psi/\psi .                             \tag{7}
 \end{aligned}
$$
第一行用 $x\mapsto2/(1+x)-1$ 的算子反单调性，并用 $M_jM_j^*\psi=\psi$。第二行因 $M_j^* H\psi$ 是 $h(X_0)$ 给定 $X_j$ 后的条件均值，且 $I+M_jM_j^*$ 介于 $I$ 和 $2I$ 间。

## 比较不同的真实层

对 $0\le i<j\le L$ 有
$$
  \boxed{\qquad
    D(p_j\Vert p_i)\le
        2\min\{j(V_j-R_j),\ (j-i)(V_j-E)\}.
  \qquad}                                                           \tag{8}
$$
令 $s=j-i$，则
$$
 \begin{aligned}
 D(p_j\Vert p_i)
    &=2p_j\log(a_j/a_i)+p_j\log(a_i/d_i)-2j R_j\\
    &\le 2W_{p_j}(s)+W_{p_j}(2i)-2jR_j .
 \end{aligned}
$$
这里 (2) 分别作用于 $g=a_j,a_i$，用 $T^s a_j=a_i,\ T^{2i}a_i=d_i$。$i=0$ 时第二项为零。先对两项都用 $t V_j$ 上界，再仅对第二项用 (4)，即得 (8)。

还可在 $p_j$ 的一步自耦合配平链下读出一组相对熵。置 $a_i=d_{-i}$（负指标也按前述幂定义），$K_i(x,dy)=T(x,y)a_i(y)d\sigma(y)/a_{i-1}(x)$。令 $P_j$ 为 $p_j$ 的一步自耦合条件核。则
$$
 \boxed{\quad
      \sum_{i=-j+1}^{j}\int D(P_j(x,\cdot)\Vert K_i(x,\cdot))dp_j(x)
                           =2j(V_j-R_j).
       \quad}                                                       \tag{9}
$$
确实每项正是 (2) 在一步、$g=a_i$ 时的差，取对数后相邻密度相消。所有条件核的输入都用同一个 $p_j$ 作平均。由此可在[共用的层距](../center-kernel/window.md#二所有长度共用同一批层距)上读出整个中心段内向外一步的条件核与该自耦合条件核的平均差。

以上不等式没有给出整数附近 $\partial_t^2 W_{p_j}$ 的体积一致模量，也没有从 (9) 还原指定中心构形下的相对熵差。正整数取值的凹性及 (7) 的单调性本身尚未推出固定中心平移。
