# 逐点直线报告后的区间、钉扎和方向差

**研究推导，待复核。** 用[正凹函数的投影式](concave.md)以及原单元[逐点直线报告](../../../ising-to-o-n/work/non-gaussianity/cascade/tangentline.md#终局直线上的分布)。下面允许不同位置残留不同半径 $R_i>0$，仍有两根完整的隐轴。

## 图和结论

每个活动位置取
$$
              s_i=(x_i,T_i,Y_i),\qquad x_i^2+T_i^2+Y_i^2=R_i^2
$$
的均匀先验，作用为
$$
    \sum_{i<j}J_{ij}(T_i T_j+Y_iY_j+\langle e_i,e_j\rangle x_i x_j)
                +\sum_i(h_i x_i-\xi_i x_i^2/2).
$$
$e_i$ 是任意欧氏空间单位向量，$J_{ij}\ge0$，$h_i$ 任意实数，$\xi_i\ge0$。允许将 $x_i$ 分别限制在非平凡闭区间 $I_i\subset[-R_i,R_i]$。有的点可固定 $x_i$，令其余角均匀。记 $r_i^2=R_i^2-x_i^2$，$K_{ij}=E_x T_i T_j$，$L_{ij}=2K_{ij}/r_j^2$。以下仅对活动点选择正凹函数 $b_i$，在区间上光滑，要求 $-b_i''>0$。允许在端点取零。置 $b_i=0$ 于固定点，$m_i=\tfrac12\sum_{j\text{ 活动}}L_{ij}b_j$。

对每一张 $x$ 表，用下面的二次型定义活动点上的正定矩阵 $G_b$，
$$
\begin{aligned}
   u^{\mathsf T} G_b u
      &=\sum_{i\text{ 活动}}
             \frac{m_i}2\left(-b_i''+\frac{\xi_i b_i}2\right)u_i^2\\
      &\qquad+\frac18\sum_{\substack{i<j\\ i,j\text{ 活动}}}
                J_{ij} b_i b_j |u_i e_i-u_j e_j|^2 .
\end{aligned}
$$
则对任一光滑 $F(x)$，
$$
 \boxed{\qquad
    \operatorname{Var} F\le E[v^{\mathsf T}G_b^{-1} v],
             \qquad v_i=m_i\partial_i F .
       \qquad}                                                       \tag{1}
$$
尤其可在第一行另加对角项
$\tfrac18\sum_j J_{ij} b_i b_j(1-|\langle e_i,e_j\rangle|)$，再删去第二行。这是另一份较弱而逐点可用的上盖。选择 $b_i=c_i(x_i-\inf I_i)(\sup I_i-x_i)$ 并删去全部场和方向收益，得到
$$
     \operatorname{Var} F\le \frac18 E\sum_{i,j\text{ 活动}}
                     \frac{c_j}{c_i}\,L_{ij}|I_j|^2\,|\partial_i F|^2 .
                                                                    \tag{2}
$$
这里 $I_j$ 是实际留下的区间，不是原单位直径。

## 全区间下的权

先不固定任何点，所有区间取满。可以再加单点光滑凹势 $U_i(x_i)$。在[交叉消去 (4)](cancel.md#先在一般隐轴数下消去一项)中，$g_i$ 换为
$$
 g_i(w)=\partial_i w_i+(h_i-\xi_i x_i+U_i'(x_i))w_i
       +\sum_j J_{ij}(\langle e_i,e_j\rangle w_i-w_j)x_j .
$$
一次分部和带 $W$ 的二次分部均照此替换。微分 $g_k$ 时多出 $(-\xi_k+U_k'')w_k^2$ 的同点项，边项改为
$J_{ki}(\langle e_k,e_i\rangle w_k-w_i)w_i$。这些改动也可直接按[投影平方公式 (5)](../../../ising-to-o-n/work/uniform-phase-diagram/center/sign.md#三平方恒等式及方差)核对。$d=2$ 的交叉抵消不变，在 $w_i=\partial_i\psi$、$a_i=b_i/r_i^2$ 下得到
$$
 ER^2\ge E\left[
   \sum_i\left(-m_i b_i''/2+M_{ii}(\xi_i-U_i'')\right)w_i^2
         +\sum_{i<j}J_{ij}M_{ij}|w_i e_i-w_j e_j|^2\right] .
                                                                    \tag{3}
$$
$R$ 是[变权散度](adaptive.md#变权的平方式)，与各点半径 $R_i$ 无关。线性解 $R=F-EF$ 的存在用[提升](design.md#线性解的存在)，半径 $R_i$ 只在固定图上引入正的缩放因子。暂取 $a_i$ 在闭区间上光滑严格正。

在 $M_{ii}$ 的一对求和中只留一个指标为 $i$，由[同点式 (2)](cancel.md#先在一般隐轴数下消去一项)有 $M_{ii}\ge b_i m_i/4$。在 $M_{ij}$ 中只留 $a_i a_j W_{ii|jj}$，
$$
      W_{ii|jj}=r_i^2r_j^2
                      (1/4-G^{(2)}_{ij}/8)\ge r_i^2r_j^2/8
$$
由隐平面共同转动即可，$G^{(2)}_{ij}$ 是单位相对角的二阶谐波。故若以
$$
                    H_i=-b_i''+b_i(\xi_i-U_i'')/2
$$
替换 $G_b$ 中括号且各 $H_i$ 严格正，则 (3) 与一次分部给相应的 (1)。对闭区间上严格正的光滑 $b_i$，用[凹最小值](concave.md#任意单点形状)将其和 $m(R_i^2-x_i^2)$ 取光滑最小值。若 $b_i''$ 全程为负，(1) 直接传到极限。下面还说明在受限区间以外允许 $b_i$ 非凹的情况。

## 区间外的延拓

先给 $b_i$ 加小正常数。将它光滑正延拓到整个 $[-R_i,R_i]$，保留在 $I_i$ 一个固定邻域上的负二阶导数上界。取非负光滑凸函数 $V_i$，恰在 $I_i$ 为零，在区间外 $V_i''>0$。例如对两端各用一次在正半轴二阶导数为 $e^{-1/t}$、负半轴为零的函数。取 $U_i=-nV_i$。则对所有足够大 $n$，$H_i$ 在全区间有一致正下界，因远离 $I_i$ 处 $b_i V_i''$ 有正下界。

再与 $m(R_i^2-x_i^2)$ 作光滑最小值。取前节的卷积宽度充分小，使过渡带内新权至少是原延拓的 $1/2$，并在上一段选择 $n$ 时已经给 $b_i V_i''$ 的项预留两倍余量。新权的负二阶导数至少为两份负二阶导数的凸组合，和球面项取最小值的非过渡带则有负二阶导数 $2m$。因此 $m$ 充分大时 $H_i$ 仍有一致正下界。先送 $m\to\infty$，再送 $n\to\infty$，得到区间版 (1)。支配收敛只需
$$
                    v^{\mathsf T}G_b^{-1}v
                         \le 2\sum_i m_i|\partial_i F|^2/H_i ,
$$
及 $L_{ij}$ 的固定图上界。再撤掉起初的常数。

固定部分 $x_i$ 的情形，把对应区间缩到目标点，取 (2) 的二次权给这些点，$F$ 不读它们。删去与其相接的方向项和它们自己的额外对角收益。取极限时它们对活动点 $m_i$ 的贡献趋零。条件律的连续性用 $x_i$ 给定后的均匀圆周参数和有界连续边权，端点半径为零也适用。由此得 (1) 的固定点版本。

## 保持两事件的相对概率

在原始有限球面图上取两个事件 $A,B$，概率 $p,q>0$。取任意两根隐轴，其余 $N-2$ 根可见。按[切向报告的构造](../../../ising-to-o-n/work/non-gaussianity/cascade/tangentline.md#软投影和极限)，把所保留的有界测试换成
$\mathbf1_A/p-\mathbf1_B/q$。得到只看可见投影和额外噪声的报告 $\mathcal A$，满足
$$
         \Pr(A\mid\mathcal A)/p=\Pr(B\mid\mathcal A)/q .
$$
报告终端的可见投影逐点写成 $y_i+x_i e_i$，$y_i\perp e_i$。其条件律恰是本页的全区间或固定点律，$R_i^2=1-|y_i|^2$，一次项包括邻点 $y_j$ 对活动方向的投影。此处事件不必只读可见坐标，有限时刻的有界测试后验随参数连续，终局按有界预测鞅收敛保持等式。

若 $A,B$ 只读隐平面长度且被一个测试 $F$ 的相隔水平集包含，则给出报告后 $F$ 只读 $x$。可直接用 (1) 检验其条件方差，或对给定报告的两个事件用同一份区间上盖。这里没有证明所有留下的 $e_i$ 之间都有方向差，亦没有从 (1) 推出一般图的统一谱隙。
