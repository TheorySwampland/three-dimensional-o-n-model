# 一般稳定极限中磁根的幂和

**研究推导，待复核。** [前缀和](fan.md)使用有限图的实稳定多项式逼近。本页直接从两变量无零点区域推出关于无限和的结论，允许一般稳定极限，无需给出增长阶或根数上界。

## 结论

给定非负磁窗 $f,g$。把磁源乘以 $-\mathrm i$ 后，假设两窗的函数 $P(x,y)$ 为整函数，$P(0,0)=1$，$P(-x,-y)=P(x,y)$，且在 $\Im x,\Im y>0$ 无零点。零场球面铁磁模型的两窗极限满足这些条件，只要采用保留归一化的复紧收敛，允许另乘无零点的偶整函数。这里用的是[两窗共同的稳定性](../../continuity/cone-source.md#实铁磁图)。

对 $u,v\ge0$，把 $P(tu,tv)$ 的正根倒数记为 $a_j(uf+vg)$，降序、计重、补零。这些方向上的根为实数，边界方向可由 Hurwitz 定理得到。设 $1\le q<\infty$ 且
$$
          \Phi_q(f+g)=\sum_j a_j(f+g)^q<\infty .
$$
则 $\Phi_q$ 在上述锥上处处有限，
$$
          B_q(t)=\Phi_q(f+t^{1/q}g)
$$
在正半轴上递增（允许常数）且凹，并有到割平面 $\mathbb C\setminus(-\infty,0]$ 的全纯延拓，在上半平面取值的虚部非负。特别
$$
             \boxed{\quad \Phi_q(f+g)\ge\Phi_q(f)+\Phi_q(g).\quad}    \tag{1}
$$
取 $q=1$ 得正虚根模倒数可和时的一次齐次凹性。

## 约束根的方向

用 $z=e^w$、$|\Im w|<\pi$。将 $P(t,zt)$ 的根倒数中满足
$\Re(e^{-w/2}\lambda)>0$ 的一半记为多重集 $\lambda_j(w)$。事实上
$$
     \min(0,\Im w)\le\arg\lambda_j(w)\le\max(0,\Im w).               \tag{2}
$$
若方向既不在这个扇形中，也不在它的相反扇形中，则 $1/\lambda$ 与 $z/\lambda$ 虚部同号且非零，矛盾。标号只需在实轴按大小排序。有限的非零根簇在基点附近可用围道分开，根的对称多项式全纯，由对数导数的围道积分求幂和即可。

对实 $r>0$ 写 $a_j(r)=a_j(f+r g)$。每个 $a_j(r)$ 连续，零处的连续性也由有限半径内的根计数给出。还有
$$
          a_j(r)\ \text{不减},\qquad
          a_j(r)\le\max(1,r)a_j(1).                                \tag{3}
$$
为说明重根处的单调性，在 $z=r$ 取一个值为 $a>0$ 的簇。簇上 $\sum(\lambda-a)^2$ 对 $z$ 全纯，在实轴非负，于 $r$ 为零，故在实轴每一枚满足 $\lambda-a=O(|z-r|)$。于是 $\lambda-a$ 的第 $k$ 个初等对称函数在 $r$ 至少消去 $k$ 阶。因此斜率多重集 $(\lambda-a)/(z-r)$ 在 $r$ 有与趋近方向无关的极限，其值沿实轴看全为实数，沿正虚方向看由 (2) 全非负。故各个 $a_j(r)$ 的右下导数非负，$a_j(r)=0$ 时也自动成立。加上任意小的正斜率后在每个闭区间只能于右端取最大，再放掉斜率即得不减性。交换 $f,g$ 并用齐次性就得第二式。

## 从实轴把可和性送入条带

令
$$
           b_j(w)=\frac{\lambda_j(w)}{1+e^w},\qquad
           L_m(w)=\frac1m\log\prod_{j\le m}|b_j(w)| ,
$$
此处按模取最大的 $m$ 枚，缺项使 $L_m=-\infty$。固定 $Y<\pi$，在 $|\Im w|\le Y$ 有 $|b_j|\le C_Y$，因为 $P$ 在原点一个邻域无零点且 $|1+e^w|\gtrsim_Y 1+|e^w|$。

$L_m$ 是次调和函数或恒为 $-\infty$。在有至少 $m$ 枚根处，只需考虑一个包含全部候选根的有限簇。该簇上 $m$ 元乘积的最大模是
$$
              \limsup_{k\to\infty}
                 \left|\sum_{|I|=m}\left(\prod_{i\in I} b_i\right)^k
                 \right|^{1/k},
$$
由幂和生成函数最近的极点可知，重数相加不会消掉极点。和在局部全纯，其对数除以 $mk$ 局部一致上有界，取上极限保留次平均不等式。最大模的连续性给出上半连续。根不足 $m$ 枚处由局部根计数知 $L_m$ 趋于 $-\infty$。

下面证明对每个 $0<s_*<\pi/q$ 都有
$$
           \sup_{|\Im w|\le s_*}\sum_j |b_j(w)|^q<\infty .          \tag{4}
$$
取 $s_*<Y<\pi$，再取 $p>q$ 使 $p s_*<\pi$。从实轴的 (3) 开始，假定 (4) 对某个 $s<s_*$ 已成立。则 $\Im w=\pm s$ 上由算术几何平均有
$L_m\le C_s-q^{-1}\log m$。在 $s\le|\Im w|\le Y$ 上用三线定理的次调和版本，在内侧沿用已知界，得
$$
       |b|_{(m)}(w)\le e^{L_m(w)}
          \le C_s'\,m^{-\frac1q
                  (1-(|\Im w|-s)_+/(Y-s))},                        \tag{5}
$$
其中左边是第 $m$ 大的模。次调和版本由最大值原理即可，减去两边的线性插值后再减 $\varepsilon((\Re w)^2-(\Im w)^2+Y^2)$，放大矩形后令 $\varepsilon\downarrow0$。

固定与 $s$ 无关的 $\delta>0$，使
$$
        p(s_*+\delta)<\pi,\qquad
        \frac pq\left(1-\frac{\delta}{Y-s_*}\right)>1.
$$
这就给 $|\Im w|\le s+\delta$ 上一致可和的 $p$ 次幂尾界。要将指数降回原来的 $q$，在 $x_0$ 为任意实数的矩形
$|\Re w-x_0|<1,\ |\Im w|<s+\delta$ 中取
$$
      c_j(w)=\frac{e^{-w/2}\lambda_j(w)}{2\cosh(x_0/2)},\qquad
      T_\varepsilon(w)=
         \sum_j c_j(w)^q
          \left(\frac{c_j(w)}{c_j(w)+\varepsilon}\right)^{p-q}
                       \qquad(\varepsilon>0).
$$
按 (2)，$|\arg c_j|\le|\Im w|/2$，括号中比值的辐角介于 $0$ 和 $\arg c_j$ 之间，全部取主支。故每项实部非负。$|c_j|\asymp_Y|b_j|$，每项的模至多 $\varepsilon^{q-p}|c_j|^p$。

这里仔细说明为何无限迹全纯。由 (5) 可取 $q<r<p$，仍有一致可和的 $r$ 次幂尾界。令 $H(c)$ 为上式的单项。在任一相对紧的子矩形，$l(w)$ 取 $1,-1,\mathrm i,-\mathrm i$ 或这四者乘 $w$。对每个 $\eta>0$，
$$
       \sum_j \Re\left(l(w)H(c_j)+\eta c_j^r\right)                 \tag{6}
$$
连续且次调和。连续性由有限非零簇的连续性及一致尾界得出。又 $\Re c^r\gtrsim |c|^r$，$H(c)=O_\varepsilon(|c|^p)$，故所有足够小的根倒数的单项实部非负。在任一点附近先分出有限簇，包含该点全部不够小的根倒数，余下的取在上述非负区域内。有限簇上的和调和。将余下部分各单项实部先减去 $\gamma>0$ 再取正部。此时在固定邻域内局部仅有限簇有贡献，和为次调和函数。在非碰撞点这是全纯分支上的正部相加，碰撞点由连续性可去。确实，有限簇相异根的数目局部取最大值的补集是离散集，可用 Vandermonde 矩阵的幂和行列式检测，恒重的分支合并计数。令 $\gamma\downarrow0$ 即得余下部分的次平均不等式。这就证明了 (6) 的次调和性。

再令 $\eta\downarrow0$，由 $l$ 的各个选择得到 $T_\varepsilon$ 和 $w T_\varepsilon$ 均调和。由 $\Delta(w T_\varepsilon)=4\partial_{\bar w}T_\varepsilon$ 可知 $T_\varepsilon$ 全纯。

在 $w=x_0$ 有 $c_j=b_j$，故 $T_\varepsilon(x_0)\le\Phi_q(f+g)$。正调和函数的 Harnack 不等式给
$$
     \Re T_\varepsilon(x_0+\mathrm i y)
          \le C_{s,\delta}\Phi_q(f+g)\qquad (|y|\le s+\delta/2).
$$
令 $\varepsilon\downarrow0$，由 Fatou 引理和 $\Re c_j^q\gtrsim |c_j|^q$ 得 (4) 从 $s$ 推至 $s+\delta/2$。常数与 $x_0$ 无关。有限次迭代即覆盖 $s_*$。

## Pick 性和凹性

由 (4)，在每个上述矩形中，$T_\varepsilon$ 局部一致有界，逐点收敛到 $\sum_j c_j^q$。故此和全纯，去掉公共因子便知 $\sum_j\lambda_j(w)^q$ 在 $|\Im w|<\pi/q$ 全纯。令 $w=q^{-1}\log t$ 得到 $B_q$ 的延拓。上半平面内各项的辐角介于 $0$ 与 $\arg t$ 之间，故有 Pick 性。

若 $B_q$ 非常数，则对 $0<x<y$，上半平面的 Schwarz–Pick 不等式在 $x+\mathrm i\eta,y+\mathrm i\eta$ 取 $\eta\downarrow0$ 给
$$
      \left(\frac{B_q(y)-B_q(x)}{y-x}\right)^2
                           \le B_q'(x)B_q'(y).
$$
因此处处 $B_q'(x)>0$。记左边括号中的斜率为 $A(y)$，固定 $x$。若某处 $A(y)>B_q'(x)$，则
$$
       \frac{d}{dy}\left(1-\frac{B_q'(x)}{A(y)}\right)
                   \ge\frac{1-B_q'(x)/A(y)}{y-x}
$$
使括号内的正量以后至少线性增长，与其小于一矛盾。故 $A(y)\le B_q'(x)$，令 $y\downarrow x$ 得 $B_q''(x)\le0$。

由 (3) 及根的局部计数，$B_q(0+)=\Phi_q(f)$，且交换两窗给 $B_q(t)/t\to\Phi_q(g)$ 于 $t\to\infty$。比较从零出发的弦斜率就得 (1)。

本页只对极限整函数本身的根求和。若另有一列有限格距根表趋于该极限，不需假定原表的 $q$ 次幂尾项一致可积，也未把逃到无穷的根计入极限和。
