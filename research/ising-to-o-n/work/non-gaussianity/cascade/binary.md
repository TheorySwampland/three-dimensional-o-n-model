# 随机格点各读一枚二值签，恢复后须有短的有序翻签

**研究推导，待复核。** 将[确定小剂量的局部恢复](local.md)改成平均只读 $o(b_R^{-2})$ 个格点，每处只读一枚带固定噪声的签。三、四分量时，每枚签可直接解释成在一张无色圈表上随机取一种圈色再作独立修改。这里用格条件将两种目标偏置下的签作有序耦合。改变总共 $o(b_R^{-1})$ 枚签便会使两个后验分离，且在翻签位置上，后验振幅之差的和必须趋向无穷。最后一个性质对所有有序耦合同样成立。

## 一个坐标的比较

给定 $x\in[0,1]$ 与平方可积目标 $P$，要求对每个有界递增函数 $f$ 有 $\operatorname{Cov}(P,f(x))\ge0$。观测一个独立噪声的 $\sqrt\lambda x+G$，$G$ 为标准正态，$0\le\lambda\le1$。记 $v=\operatorname{Cov}(P,x)$。解释的方差满足
$$
       \operatorname{Var}\mathbb E[P\mid\sqrt\lambda x+G]
                                      \le C\lambda v^2.              \tag{1}
$$
常数绝对。事实上对任意 Lipschitz 函数 $g$，考虑 $\operatorname{Lip}(g)x\pm g(x)$ 得
$|\operatorname{Cov}(P,g(x))|\le v\operatorname{Lip}(g)$。在标准正态参考律下的似然为
$$
         L_y(x)=\exp(\sqrt\lambda yx-\lambda x^2/2).
$$
有 $\operatorname{Lip}(L_y)\le\sqrt\lambda(1+|y|)e^{|y|}$ 及 $\mathbb E L_y\ge e^{-|y|-1/2}$。将 $\operatorname{Cov}(P,L_y)^2/(\mathbb E L_y)$ 对参考律积分即证。

固定 $0<p<1,\ 0<\eta\le1/2$，另取独立抽签，给定 $x$ 时签 $Y\in\{0,1\}$ 取一的概率为
$$
                      \kappa(x)=p+\eta(x-p).
$$
其解释方差恰为 $\eta^2 v^2/\operatorname{Var}Y\ge4\eta^2 v^2$。因此若在读数以前以独立概率
$$
                        \delta=C_0\lambda/\eta^2\le1               \tag{2}
$$
决定读这枚签，未读时只报空，$C_0$ 充分大，则这一方案的解释方差不少于 (1) 中的实际值。

若有一表振幅 $x_i$ 满足格条件，且 $\mathbb E[P\mid x]$ 逐坐标递增，可以把一批独立逐点高斯报告全部替换为上述抽签，保持这个方差比较。确实每次只替换一个位置，先给出所有其余位置的报告，这只是对振幅先验乘逐点正因子，仍满足格条件。给定该历史后用单点比较再积分即可。不要求 $P$ 只读被报告的位置。

## W 下允许的读签数

取三维最近邻零场铁磁球面，$N=d+e$，$1\le d,e\le2,\ N=3,4$，令 $x_i=|P_A s_i|^2,\ p=d/N$。取[偶周期磁化率端点](../../continuity/endpoint.md#定理)的全格态、W 和[纯牛顿平台](../plateau/selector.md)的可积二荷纪录。写
$$
                  n=R^3,\qquad b=b_R,\qquad Y_R=n b^2\to\infty.
$$
先送偶周期体积，再送格距。只用固定有界开盒 $B$，读签范围是 $I=\{i:i/R\in B\}$。

由[局部恢复](local.md#结论)，有 $\tau_R\downarrow0$，令 $\lambda=\tau_R/Y_R$。固定 $\eta$ 用 (2) 各点独立选取读签集合 $J\subset I$，记所选位置连同签表为 $\mathcal Y$。则原局部恢复结论中所有可由单块高斯报告恢复的块磁平方仍可从 $\mathcal Y$ 恢复。特别有
$$
             \mathbb E |J| \lesssim_B \frac{\tau_R}{\eta^2 b^2}.
$$
事实上对非负光滑窗，第一块的平滑磁平方以及第二块的相反数，在给定振幅后的条件均值递增，见[零场磁表](../discovery/table.md#同一个选集)。先固定平滑半径，使用 (1)–(2) 的逐点替换，再依原文取双极限。带号测试拆成两份非负光滑测试，有限批测试只用同一份签。上述论证也适用于 $\eta=\eta_R$，只要 (2) 可行。

还可取一个仅依赖原振幅的二值目标 $D\in\{0,1\}$，逐坐标递增，使得
$$
            \epsilon\le \Pr(D=1)\le1-\epsilon,\qquad
                          \mathbb E\operatorname{Var}(D\mid\mathcal Y)
                                               \longrightarrow0       \tag{3}
$$
其中 $\epsilon>0$ 固定。确实取一个有恢复的非退化块测试，选其定向使条件角均值递增。使平滑误差及预测误差沿同一对角列趋零，再以给定全部振幅后的均值代替该测试，因为给定振幅后报告独立，替换的二阶误差也趋零。对极限分布选一个两侧各有正质量的连续点，取超过该点的指示即可。

## 有序翻签和后验相对熵

固定读签位置 $J$，令 $y^+,y^-$ 分别有给定 $D=1,0$ 的签律。可以在两者间作逐坐标有序耦合 $y^+\ge y^-$。一个可行方式是先作两份振幅的有序耦合 $x^+\ge x^-$，再在每个位置用一枚公共均匀数抽签，均匀数独立于 $J$ 和振幅。振幅耦合的存在由正关联给出两律间的随机序。具体可先分格，任意向上封闭的格集的概率在正侧更大。将负侧每个格的质量只向不小于它的正侧格输送，任意一批负侧格的总质量不超过其向上闭包在正侧的质量，由有限网络流的割条件即可输尽。格距送零用紧性及偏序的闭性。只需给盒内的有限批振幅作耦合，本论证不要求其它振幅也在耦合内。

以下对任意这样的**签**耦合成立，$J$ 仍取独立抽样的分布。记
$$
        S=\{i\in J:y_i^+\ne y_i^-\},\quad
        M_i(y)=\mathbb E[x_i\mid J,y],\quad
        \Delta_i=M_i(y^+)-M_i(y^-).
$$
后验均值使用无偏原图，计算时**不给** $D$。由格条件及各点似然的比值单调，$\Delta_i\ge0$。有
$$
 \boxed{\quad
          \mathbb E |S|\lesssim \frac{\tau_R}{\eta b},\qquad
                   \eta\sum_{i\in S}\Delta_i
                          \longrightarrow\infty\quad\text{依概率}.
       \quad}                                                       \tag{4}
$$
在第一种有序耦合下，给定 $x^+,x^-$ 后 $S$ 在整个 $I$ 上是独立抽取的，选中率为 $\delta\eta(x_i^+-x_i^-)$。这附加的抽取说明不要求先固定 $J$。

确实，写 $r=\Pr(D=1)$，则
$$
   \mathbb E|S|
       =\frac{\delta\eta}{r(1-r)}
                  \operatorname{Cov}\left(D,\sum_{i\in I}x_i\right).
$$
由[二荷和的矩界](../../large-charge/tensorhardy.md#结论)与可积纪录，末协方差至多 $C_B n b$。代入 (2) 即得首式。

令 $\pi^+,\pi^-$ 分别为给定 $J,y^\pm$ 时全部原始资料的后验。由 (3)，
$$
           \pi^+(D=1)\to1,\qquad \pi^-(D=1)\to0
$$
依概率成立。事实上两份误判概率的均值恰为 (3) 中的平均条件方差分别除以 $r,1-r$。所以两方向的相对熵都依概率趋向无穷，只须限制到事件 $D=1$ 的二点分布。这些后验相对于原图的密度比都是逐点似然之积再归一。于是有精确等式
$$
 \begin{aligned}
   \mathrm{KL}(\pi^+\mid\pi^-)+\mathrm{KL}(\pi^-\mid\pi^+)
     &=\sum_{i\in S}\big(\pi^+[h(x_i)]-\pi^-[h(x_i)]\big),\\
     h(s)&=\log\frac{\kappa(s)}{1-\kappa(s)}.
 \end{aligned}
$$
因 $0\le h'\le C_p\eta$，$C_p\eta s-h(s)$ 递增。用相同的似然比单调性及后验格条件，右侧至多为 $C_p\eta\sum_{i\in S}\Delta_i$，证得 (4)。

同样对全部位置，即使未读签，也有
$$
                 \mathbb E\sum_{i\in I} \Delta_i\lesssim_B n b .
$$
确实左侧乘 $r(1-r)$ 等于 $\operatorname{Cov}(\mathbb E[D\mid\mathcal Y],\sum_{i\in I}x_i)$。因此未排除的情况是翻签集恰选中后验均值改变很大的位置。即使 $\eta$ 固定，典型翻签位置的平均变化除以 $b/\tau_R$ 也必须依概率趋于无穷，即 $(\tau_R/b)|S|^{-1}\sum_{i\in S}\Delta_i\to\infty$，在 $S$ 为空时约定为零。

## 在圈表上读取

沿[无色圈的独立染色](../amplitude/sparse.md#给定无色圈的独立染色)，给每处已选点独立按各圈的份额 $L_{i\gamma}$ 和单点余量 $s_i^*$ 抽一个编号。抽到圈就用它的独立 Bernoulli$(p)$ 色，抽到余量就另用本站的 Bernoulli$(p)$ 色。再以概率 $1-\eta$ 将该点输出改为新抽的独立 Bernoulli$(p)$ 色。所得签的联合律正是上面的签律。这里所说的是边缘的签表，不保留原始振幅盒。若还要保留实际振幅，抽到余量时必须使用该处随机 Beta 参数的签，边缘化后才是 Bernoulli$(p)$。

对给定 $J$，忘掉颜色但保留抽取和修改的全部编号，就得到 $J$ 的一份随机分割 $\mathcal P$。同一块用一个共同的 Bernoulli$(p)$ 色，各块独立。令 $\Xi_{ij}=\operatorname{Cov}(x_i,x_j)$，则对不同的 $i,j\in J$，
$$
           \Pr\{i,j\text{ 同块}\mid J\}
                      =\frac{\eta^2}{p(1-p)}\Xi_{ij}.
$$
故给定 $i\in J$，与它同块的**其它**点数期望为
$$
              \frac{\delta\eta^2}{p(1-p)}
                    \sum_{j\in I\setminus\{i\}}\Xi_{ij}
                                  \lesssim_B \tau_R.
$$
最后一步只用可积纪录上的二荷行和。特别是抽到的绝大多数位置都用各自独立的颜色。

当 $N=4,\ d=e=2$，令 $L(y)$ 为签表相对独立公平签的密度，仍固定 $J$。令 $\mathcal P,\mathcal P'$ 为两份独立分割，以两边的块作顶点，每个位置在其所属两块间连一条边，保留重边。记所得图的连通分量数为 $k$。则
$$
      \mathbb E_{\rm fair} L^2
            =\mathbb E_{\mathcal P,\mathcal P'}
                    2^{\,|J|-|\mathcal P|-|\mathcal P'|+k}.
$$
确实，给定一张分割的密度是 $2^{|J|-|\mathcal P|}$ 乘签在每块常值的指示。两份都满足时签的总选择数为 $2^k$。这里的指数是两份分割合并所得图的圈数，即边数减顶点数再加连通分量数。这个公式仍有可能受大量局部小圈控制，未将它变成对 (4) 的上界。
