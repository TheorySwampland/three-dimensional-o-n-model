# 两个实际时刻共用一端正驻定律的次数运算

**研究推导，待复核。** 取[真实高阶展开 (1)](model.md#结论)及[驻定端的单侧上盖](../analytic/positivepeak.md#正向差只付驻定端的罕见概率)。$p=p_z$ 是同一份正驻定字母律，$q_j^1,q_j^2$ 为两条同规则的实际字母链，可取同一轨道的不同起点。方向差记为 $\Delta X=X^1-X^2$。每个预定结论在一个固定倍 $L=\log(e/d)$ 的内窗给出，先要求足够宽的固定倍外窗及充分小的固定折扣。给定
$$
       1<\rho<\infty,\quad a\ge4,\quad m_0>1,\quad
                       d^{m_0}\le \delta\le d\downarrow0 ,
$$
在外窗要求
$$
 \boxed{\qquad
      d_{\rho,a}(q_j^i,p)\le d e^{\lambda|j|}\quad(i=1,2),
       \qquad d_{\rho,a}(q_j^1,q_j^2)\le\delta e^{\lambda|j|}.
       \qquad}                                                      \tag{1}
$$
可把比 $d^{m_0}$ 小的互距上盖抬到 $d^{m_0}$，$m_0$ 可任意预定。未要求两个时刻之间的路径留在当前片内。允许全部额外物理荷。

## 只对一份输入付互距

保留[单份次数](degree.md#次数的含义)的 $\mathcal O_k,\mathcal O_k^*,\mathcal O_k^0$。对 $\delta\le e\le d$，$k\ge1$，另记
$$
 \begin{array}{lll}
    X=\mathcal D_k(e)&\text{若 } |X|_{s,m}\le
        C e\,d^{\min(k-1,\rho/s-1)-\epsilon}, &1<s<\rho,\\
    D=\mathcal D_k^*(e)&\text{若 } |D(f)|\le
        C e\,d^{\min(k-1,\rho(1-1/u)-1)-\epsilon}|f|_{u,M},
                                             &u>\rho'=\rho/(\rho-1),\\
    b=\mathcal D_k^0(e)&\text{若 } |b|\le
        C e\,d^{\min(k-1,\rho-1)-\epsilon}.&
 \end{array}                                                        \tag{2}
$$
$k=\infty$ 时直接用第二个上限。都按先给定有限个目标和任意小 $\epsilon>0$ 使用，$M$ 可依赖 $u,\epsilon$。其余槽有单份次数 $k_i\ge0$ 时，恰有一枚槽用 (2)，则[多线性算子](tempered.md#多线性乘积的预算)及对偶复合都可用 (2) 的 $k+\sum_i k_i$ 次。理由是在分配倒数矩预算时，先为用互距的槽留下 $1/\rho$，其余按原来的次数相加分配，把这一枚槽的次数减一。可以先增加预留的一份任意小余量，让它的矩严格小于 $\rho$，或泛函的测试矩严格大于 $\rho'$。若是泛函本身用互距，则从 $1-1/u$ 给它留出该份额。$J$ 仍将 $\mathcal D_k(e)$ 送到 $\mathcal D_k^0(e)$。任意幂余项只须做到 $d^A$，其中 $A>m_0+\rho$。

## 截断概率的实际读取

令 $\psi:[0,\infty)\to[0,4]$ 为固定 Lipschitz 函数，在 $[1/2,2]$ 上等于自身变量，在 $[0,1/4]\cup[4,\infty)$ 上为一。对 $q=q_j^i$ 置
$$
    \Psi_r(q)=\psi(q_{B_r}/p_{B_r}),\quad D_r^p=\Pi_r^p-\Pi_{r-1}^p,\qquad
      \widehat q(f)=p f+
          \sum_{r\ge0}p[(\Psi_r(q)-1)D_r^p(f-p f)].
$$
不同于直接取好集指标，本次变化的截断是连续的。仍有 $\widehat q(1)=1$，$\widehat q-p=\mathcal O_1^*$，且
$$
           \Delta\widehat q=\mathcal D_1^*(\delta),\qquad
          |\Delta(\widehat q-q)(f)|
                  \le C(1+n)^C\delta d^{\rho-1-\epsilon}\|f\|_\infty
                                                                    \tag{3}
$$
对 $B_n$ 柱成立。任一端单独的末式上盖用 $d^{\rho-\epsilon}$。确实写
$$
          g^{12}_R=(q^1_R-q^2_R)/(q^1_R+q^2_R)
$$
于任一公共有限记录 $R$。两份 $\psi$ 的差至多 $C |g_R^{12}|$，差不为零时 $p_R\le4(q^1_R+q^2_R)$。所以各层差在 $p$ 的 $\rho$ 阶为 $C(1+r)^C\delta e^{\lambda|j|}$。对末式，将读取中的 $\Psi_r$ 换成原密度就还原真实积分。原密度差减去截断差仅在至少一个比例越出 $[1/2,2]$ 时非零，乘上 $p$ 后模至多 $C|g^{12}_{B_r}|(q^1_{B_r}+q^2_{B_r})$。该并集在 $p+q^1+q^2$ 下质量至多 $C(1+r)^C d^{\rho-\epsilon}$，对另一侧的质量可按其自己的比例检验分开。Hölder 后逐层相加即可。

另有对半宽 $n$ 的变动测试 $Y$，
$$
       |(\widehat q-q)(Y)|
          \le C(1+n)^C d^{\rho(1-1/s)-\epsilon}\|Y\|_{s,p+q},
                         \qquad 1<s<\infty .                       \tag{4}
$$
这里不能直接在 $q$ 上给 $p$ 的投影增量使用 Jensen。先用 $pY+p[(\Psi_n(q)-1)(Y-pY)]$ 代替 $\widehat q(Y)$。它和真实积分的差按坏集 Hölder 正是 (4)。原读取与它的差对每层只涉及
$$
        \Psi_r(q)-\Pi_r^p\Psi_n(q),\quad r\le n .
$$
这在 $p$ 下有共同模界，一阶至多 $C(1+n)^C d^{\rho-\epsilon}$，因为未截断的两份密度经同一投影后准确相等。插值并按层相加即得。

## 势只用一侧的保护

对来自 $q$ 的变量，本组文章用 $\natural$ 表按 $q$ 各自的局部增量读取，只在 $p_R>2q_R$ 时把该增量置零。按[单侧上盖 (1)](../analytic/positivepeak.md#正向差只付驻定端的罕见概率)，在每个半宽为 $L$ 固定幂的有限表上，被删部分在 $p$ 下有任意预定幂 $d^A$ 的质量上盖。每一份受保护的读数都有本律高矩上盖的固定倍。因此[共同盒换律](degree.md#换律时只去掉固定比例以外)的误差可在 $p$ 上改为任意预定 $O_{\mathcal S}(d^A)$。对半宽 $C(n+L^2)$ 的柱或条件给值也允许 $C(1+n)^C d^A$，超过该单侧结果规定的小幂半宽时，以零阶粗界及增加半宽权处理。后文只有在需要这种读取时才作此限制。

对于原始对数 $l_i=\log(q_R^i/p_R)$，各自在 $p$ 的矩有[单份 (2)](degree.md#换律时只去掉固定比例以外)；其差在 $p$ 下为 $\mathcal D_1(\delta)$ 的无权矩上盖，另乘 $C(1+n)^C$。确实 $|l_1-l_2|\le C(1+n)^3 |g_R^{12}|$，由逐字正底及 $2\operatorname{arctanh}$ 直接得出，再在 $p_R\le2q_R^1$ 上用 (1)，另一部分用单侧任意幂。对于 $\|f\|_\infty\le1$ 的真实有限条件预测 $Y_i=E_{q^i}[f\mid\mathcal D]$，还有
$$
       \|Y_1-Y_2\|_{\rho,p+q^1+q^2}
                   \le C (1+n)^C\delta d^{-\epsilon}.              \tag{5}
$$
在 $q^1+q^2$ 的混合律下，若 $|g_\mathcal D^{12}|\le1/2$，用 $C E[|g_R^{12}|\mid\mathcal D]$，其余用 $4|g_\mathcal D^{12}|$，$R$ 是同时看见 $f$ 和条件资料的公共记录。Jensen 和单侧的转移给 (5)。上述比较中未要求 $q_R^i\le C p_R$。
