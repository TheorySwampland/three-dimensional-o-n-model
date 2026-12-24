# 未归一的局部修正及有序点的输入

研究推导，待复核。以下取三维最近邻单位球面，$N$ 充分大，$|\beta-NG_0|\le C_0$。本组估计在这一整段成立，既不要求不可和，也不要求零磁化。用[临界平移](shift.md)的 $U,J,F,G=U/b$ 和[双窗口](weak.md)的记号。写 $\langle x\rangle=1+|x|_\infty$，$\lesssim_*$ 允许乘 $C\log^C(2N)$，常数可依赖 $C_0$。

## 结论

一致有
$$
 \boxed{\quad
 \big\|\beta\mathcal Lg-N\mathbf1_0-F\big\|_\infty
                                               \lesssim_* 1/N .
 \quad}                                                               \tag{1}
$$
以下还会使用
$$
 \begin{gathered}
       \|g-G\|_\infty+m_*^2+|2-\delta-D^*_0|\lesssim_*1/N,\qquad
       \delta=N-6\beta(1-g(e_1)),\\
       |\beta\mathcal Lg(x)|\le Cg(x)\quad(x\ne0),\qquad
       g(x)\lesssim1/\langle x\rangle\quad(|x|\le C N^{4/5}).
 \end{gathered}                                                       \tag{2}
$$
$D^*_0$ 为[对角测试](../../../ising-to-o-n/work/phase-diagram/diagonal.md)的无限核行和。所有外插位置都只涉及零场周期极限 $g$。

## 有序点

零磁化时 (2) 见[短程的常数](smooth.md#短程的常数)。有序时 $g$ 不可和。为涵盖 $\beta>NG_0$ 的一小段，说明前面窗口证明中用到逆温上限的地方。由[钉点比较 (1)、(5)](../../../ising-to-o-n/work/phase-diagram/window.md)有 $0\le\delta\le2$ 及 (2) 的第二行第一项。取 $t=4/\beta$ 得
$$
 m_*^2\le 2(\beta-N U_t(0))/\beta\lesssim 1/\sqrt N .
$$
红外界给 $\|g-G\|_\infty\le 2m_*^2+G_0/b-1$，故不论 $G_0/b-1$ 的符号，都有[原窗口 (3)](../../../ising-to-o-n/work/phase-diagram/mass.md#一结论)。该文第二节至末节的系数只需 $b$ 在正紧区间，以上三条界及不可和性足以照用。具体地，末段比较得
$\beta\ge NG_0-C N^{1/4}\log(2N)+\tfrac12\beta m_*^2$，故
$\|g-G\|_\infty\lesssim N^{-3/4}\log(2N)$。再用[多对数窗口](mass.md#红外亏量在短距离的常数部分)。其亏量密度是 $\widehat G$ 减去非原子的谱密度，仍然非负，截距 $\theta=1-G_0/b$ 可正可负。该文末步只需把 $\beta-NG_0\le0$ 换成 $\le C_0$。于是 $\beta m_*^2\lesssim_*1$ 且 $|2-\delta-D^*_0|\lesssim_*1/N$，得到 (2)。

在任意平移的半径 $s\le C N^{4/5}$ 盒内 $\sum g\lesssim s^2$，直接用 (2) 第一行和 $G$ 求和即可。因此[矩形窗口的计算](weak.md#矩形测试的计算)及其中对指定远标签的展宽都适用。用到的远点相对变化也不受有序点影响。具体地，由 (2) 可在 $|x|\le c N^{9/10}$ 上用一次倒数界，由[小尺度对角读数 (3)](mass.md#对角读数与远点的关系)或[短程 (4)](smooth.md#短程的常数)有
$$
 |\beta\mathcal Lg(x)|\lesssim_* (\langle x\rangle^{-2}+N^{-1})g(x)
                 \qquad(g(x)\ge N^{-20},\ x\ne0).
$$
故按[远点附近的局部差分](cancel.md#初始界的半径)对 $g+N^{-16}$ 作估计，任一 $H\le\min(|a|_\infty,N^{4/5})$、$g(a)\ge N^{-15}$ 的源均有
$$
       g(a-u)\asymp g(a),\qquad
       |g(a-u)+g(a+u)-2g(a)|\lesssim_* |u|^2g(a)/H^2
                              \quad(|u|\le cH).                     \tag{3}
$$
此处在 $Q_{H/2}(a)$ 上 $|\mathcal L(g+N^{-16})|\le C H^{-2}(g+N^{-16})$。对极远的光滑源，采用[先作较小平均](smooth.md#先作较小的平均)及该文的相对方程 (2)。其证明仅依赖 (2)、(3) 以及上述窗口界和原图的反射正性。用 $|\mu|\lesssim_*1/N$，得该文的 $\gamma_{\rm old}$ 在原外区满足 $|\mathcal L\gamma_{\rm old}|\lesssim_*N^{-2}\gamma_{\rm old}$，且 $\gamma_{\rm old}/g\to1$ 一致。因而在 $|a|_\infty\ge2N^{4/5}$，$g$ 在 $Q_{N^{4/5}/8}(a)$ 上与 $g(a)$ 一致可比。在 $|a|_\infty>2N^{7/8}$ 时，甚至由半径 $N^{7/8}$ 的内点差分得到相对变化为 $o(1)$。在更近处直接用 (2)。

## 三点积的一个平均

在任意两处 $a_1,a_2$ 固定一条插入边 $A=(a_1,a_2)$，不除以 $g(a_1-a_2)$。以 $C_{ij}=s_i\cdot s_j$ 记
$$
 \begin{aligned}
   R_{ij}'&=N\operatorname{Cov}(C_A,C_{ij}),\qquad
   D_i'=\sum_{\alpha=1}^2\mathbf1_{i=a_\alpha}g(a_1-a_2)
                           +b\sum_{l\sim i}R_{il}',\\
   B^{pq}_{ij}{}'&=N^2\kappa(C_A,C_{pq},C_{ij}),\qquad
   W_i^{pq}{}'=b\sum_{l\sim i}B^{pq}_{il}{}' .
 \end{aligned}
$$
取 $p,q$ 各在边长 $s$ 的盒中，$s\le C\sqrt N$。若 $\rho(p,q)$ 在这两盒的积上是[双窗口](weak.md#结论)的光滑平均权，则
$$
           \left|\sum_{p,q}\rho(p,q) W_p^{pq}{}'\right|
                                                 \lesssim_* 1/s .     \tag{4}
$$

确实由[插入边局部化 (1)](outer.md#单次对角的局部化)有
$$
 |D_i'|\lesssim_*\sum_\alpha\langle i-a_\alpha\rangle^{-2}+N^{-4/5}.
$$
该证明在本页条件下只多出换核时的对数幂。用[三点积方程 (3)](response.md#两次求导)，对两个端点的接触行分别保留，采用中心 $p$、半径 $s$ 的对角测试。按[第二次测试](weak.md#在插入端作第二次测试)的记号，$t$ 是两活动位置 $i,j$ 到 $p$ 的较大距离，$d$ 是 $i,j$ 之距，均为加一后的光滑二进层。测试质量 $O(d^2/t)$。

* 左侧分部用 $|B'|\le C$ 即为 $O(1/s)$。换核、$N^{-1}$ 倍项均由粗界至多支付 $O_*(s/N)$。
* $D_i' A^{pq}_{ij}$ 中固定 $i,j$，对 $p,q$ 分别取尺度 $t,s$ 的平均，得到 $C/\sqrt{ts}$。$i$ 的边缘权可按尺度 $s$ 平均，故每层代价 $\lesssim_* (s^{-2}+N^{-4/5})\sqrt{t/s}\lesssim_* 1/s$。
* 对 $\lambda_i^{pq} R_{ij}'$ 用[局部化 (1)](outer.md#单次对角的局部化)，$\lambda_i^{pq}$ 的两个平均至多花费 $O_*(1/(t^2s)+N^{-4/5}/\sqrt{ts})$，再乘测试质量即够。
* 两个原插入端及 $i=q$ 行直接用行绝对和与剩余指标的平均，至多 $O(s^{-2})$。$i=p$ 的三项主部为 $R'_{qj}-g(p-q)R'_{pj}-g(p-j)R'_{pq}$。第二项按 $q$ 平均 $g$ 即够。另两项固定 $j-p$，两个活动标签作尺度 $s$ 的平均得 $C/s$，因为不必保留指定远腿。行绝对和有界，证得 (4)。

$a_1=a_2$ 时 (4) 直接成立。活动插入 $p=q$ 时 (4) 左侧的相应读数也为零。方程中若需对重合边照写两个接触行，两个行的代数和同样为零。

## 回到局部主项

对[全格上的方程 (4)](shift.md#全格上的局部主项)取 $A=(0,a)$ 及中心零、半径 $\lfloor\sqrt N\rfloor$ 的测试。左侧分部按[双窗口的分层](reflect.md#允许稍微偏心的对称源)作两活动指标的平均，代价 $O_*(1/N)$。误差项是 $N^{-1}$ 乘 $R'$ 的常数倍、两条接触行上的 $R'$ 及 $W_p^{pq}{}'$。在到中心较大距离为 $t$、两点间距为 $s$ 的层上，测试绝对质量至多 $C s^2/t$，用 (4) 及 $R'$ 的两个平均可再乘 $O_*(1/s)$，接触行直接求和。故总误差 $O_*(1/N)$。

把 $g$ 换成 $G$ 的误差由上面的 $D_i'$ 界及
$\sup_z\sum_i\langle i-z\rangle^{-2}\langle i\rangle^{-2}\le C$
至多为 $O_*((1+\sqrt N N^{-4/5})/N)$。源项两行的换核用 (2)，去截断用单行误差 $O(1/N)$。余下的卷积即[全格上的局部主项](shift.md#全格上的局部主项)，得到 (1)。
