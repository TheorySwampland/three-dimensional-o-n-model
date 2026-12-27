# 临界体积律所在的物理荷

**条件推导，待复核。** 对三维最近邻自由 XY 在 $\beta_\chi$ 的一列伸缩不动磁场 $P_j\to P$，若[三次逃逸](../oddgain/packing.md#选择临界尺度)发生，则[正的底投影](../oddgain/carrier.md)中每一条非负极射线对应极限场的**一个完整非磁特征标空间**。该特征标的全物理径向能量从三开始，底层单重。其上[体积律](../oddgain/volume.md)可用任一份正则两孔的条件乘积 $q$ 作参考测度。没有假定 W，亦未断言这种极射线存在。

## 哪些乘子能保持物理时间

在单个不动场 $P$ 上，记 $\mathcal K$ 为完整物理真空空间，$\mathcal H$ 为磁空间，$H$ 为物理时间能量。用[两孔表示](../armmotion/product.md#坐标)写成
$$
         \mathcal K=L^2(q),\quad \mathcal H=L^2(\{k>0\},q),\quad
         \Omega=\sqrt k,\quad \mathcal D=L^\infty(q).
$$
$\mathcal D$ 是[有界面片的磁乘子生成的代数](../armmotion/masa.md#结论)，$G\subset\mathcal D$ 是[紧交换对称群](../comparison/symmetry.md#平行平移自动对易)，$\mathcal K_\chi$ 是其特征标空间。用 $\operatorname{vN}(G)$ 表群生成的冯诺依曼代数。有
$$
   \boxed{\quad
      \mathcal D\cap\{e^{itH}:t\in\mathbb R\}'
             =\operatorname{vN}(G)
             =\left\{\bigoplus_\chi c_\chi\,1_{\mathcal K_\chi}:
                                           \sup_\chi |c_\chi|<\infty\right\}.
   \quad}                                                            \tag{1}
$$
右侧包含于左侧由[物理演化](../cofinal/intrinsic.md#从时间零恢复物理演化)及紧交换群的谱分解。以下证明反向，特别不需要整面芽由线性磁迹生成。

给定实光滑空间测试 $g$，支在有界矩形内。由于 $2\Delta<2$，对 $g$ 先涂抹空间，二点 $|x|^{-2\Delta}$ 在平面局部可积，故时间趋零的欧氏平均有真二阶极限 $\Phi_0(g)$。它在[局部面芽](sheet.md#整面与局部记录)中，各有界函数是 $\mathcal D$ 的乘子，属于任意略大矩形的物理代数。对其压到磁空间取乘法算子并以物理时间平移，记作 $A(t,g)$。它的全部谱投影都有局部物理提升，且这些提升在 $G$ 下不动。对包含该片的稍大双锥，这是[连通开区的磁压缩](lift.md#连通开区的单次压缩)和[两网相同](equal.md)给出的正规忠实提升。小片支撑也可先用开矩形分割再逐片取和。

固定一只有界双锥 $O$。其严格内部的所有上述 $A(t,g)$ 的谱投影生成 $M(O)$。为证此事，取实 Gevrey 时空窗 $f$ 紧支在 $O$，在需要时用 Gevrey 分割使每一空间支撑可用同一严格内矩形。记 $A=\overline{\phi(f)}$。有
$$
                A\Omega=\int A(t,f(t,\cdot))\Omega\,dt .
$$
这是向量范数积分。确实正侧薄带平均给平面迹的反射向量，其正时间平移为热半群，故按磁两点谱表示，它就是实时间涂抹前的零时向量。也可先在每个空间测试上保留正时间 $\epsilon$，对所得热向量作实时间平移和积分，再用平面二阶界及 $e^{-\epsilon H}\to1$ 取极限。

取一只与 $\overline O$ 严格类空分离的小开球 $U$。上式在 $y\in M(U)\Omega$ 上也成立，将产生 $y$ 的有界算子同时移入积分即可。若 $T$ 与所列全部谱投影对易，则对 $y,z\in M(U)\Omega$，
$$
     \langle Ay,Tz\rangle
           =\int\langle A(t,f(t,\cdot))y,Tz\rangle\,dt
           =\langle y,TAz\rangle .
$$
由[旁侧小球图核心](entire.md#任意旁侧小球的图核心)，$T$ 与 $A$ 强对易。故所述谱投影确实生成 $M(O)$。这一步只用了空间测试含一个时间参数的积分，未假定实时间乘积的逐点定义。

现在任取 (1) 左侧的乘子，它与刚才所有谱投影的物理提升交换，故与每个 $\mathcal F(O)^G$ 交换。这里 $\mathcal F$ 为物理网，对 $O$ 用了有界双锥的真空分离及 $c(\mathcal F(O))=M(O)$。由[全平面物理代数不可约](../cofinal/exact.md#切开任意有限条直线)，递增穷竭的双锥代数生成 $B(\mathcal K)$。对有界强逼近取 Haar 平均，有
$$
                  \bigvee_O\mathcal F(O)^G=B(\mathcal K)^G .
$$
其对易子为 $\operatorname{vN}(G)$，证得 (1)。

## 同一底射线的全部能级

沿[临界尺度](../oddgain/carrier.md#截在同一概率尺度)用同一自由超滤，把 $L^2(d\mu_j/p_j)$ 中的函数先除以 $\sqrt{p_j}$。下文实空间均可复化。记 $\mathscr U_2$ 为得到的磁二阶超积，$\mathcal B=L^2(X,\sigma)$ 为其中稀有记录生成的闭序理想，$K=[256^{-D_j}]$。写
$$
                  \mathcal H_*=(\ker K)^\perp\subset\mathscr U_2 .
$$
这里 $\mathcal H_*$ 是有界径向能带超积的闭包。按[变化磁谱 (1)](../copy/sector.md#结论)及[完整物理谱 (1)](../copy/physical.md#结论)，它是 $\mathcal K$ 中的若干整个特征标空间之和，径向能量即 $D_{\rm p}$ 的限制。此识别保持绝对值。具体地，各行球反射图到平面图的换图在[球面共同芽](../oddgain/fixed.md#有限带在真球上的矩)和[平面共同芽](sheet.md#整面与局部记录)上按磁场共形变换搬运条件期望，故保序且逆亦保序。再用[乘积超滤的包含](../cofinal/family.md#一个共同的嵌入)及[两孔换图的正锥](../cofinal/polar.md#实正锥与乘法)，两层识别都在原格非负锥上取限制。因此 $\mathcal H_*$ 在 $\mathscr U_2$ 中对绝对值闭，在 $\mathcal K$ 中还是序理想。

取 $V=\mathbf1_{\{3\}}(D_*)\mathcal B$ 的一条非负极射线，$S$ 为其支撑。因正的底投影，$V$ 有不交非负基。写
$$
      \mathcal B_S=L^2(S,\sigma),\qquad
      \mathcal L_S=\mathcal B_S\cap\mathcal H_* .
$$
将[底投影的一阶矩](../oddgain/volume.md#底投影的一阶矩)中按正本征向量截幅的论证用于这一条射线，得到 $\mathcal B_S$ 约化 $K$。再按[偏心球的一阶导数](../oddgain/carrier.md#偏心球的嵌入)，它约化所有 $J_{z,s}$ 和有限能带上的升降作用。具体地，$\mathcal B_S$ 与其正交补均由非负部分张成，故同心处过两部分的非负矩阵元从零起，中心导数为零。$S$ 上的三次能量空间恰为所取直线。

因 $K$ 的支撑投影保留 $\mathcal B_S$，$\mathcal L_S$ 是 $\mathcal B_S$ 的有限能带闭包，且作为 $\mathcal H_*$ 中的子空间是序理想。因而它在 $L^2(q)$ 中也是闭序理想，投影 $Q_S$ 属 $\mathcal D$。又 $Q_S$ 与物理时间群交换。为核对后项，在各行按[径向生成元表](cayley.md#径向坐标中的实时间生成元)用
$$
                     H_j=D_j-\tfrac12(P_{0,j}+K_{0,j})
$$
在有限能带上的作用。这里 $K_{0,j}$ 是降算子。等式在有限带上的强作用亦可从该表的弱式得出，对实时间平移取全空间紧支磁词的共同核心，再把生成元移到有限带。该核心稠密且在时间群下不变。由[有限带线性界](../oddgain/rare.md#保留一个严格低于三的能量)，能量不超过 $h$ 时
$$
                        \|H_j^m\xi\|\le C^m(h+m+1)^m\|\xi\|.
$$
每次作用只增宽一级，按导数传递，$\mathcal L_S$ 的任一有限带向量在全部这些幂下仍落入 $\mathcal L_S$。逐层 Taylor 级数在零点有独立于 $h,j$ 的正收敛半径。按[真实时间交织 (3)](../cofinal/family.md#一个共同的嵌入)取极限，再由稠密性和群律，得所断对易性。

由 (1)，$\mathcal L_S$ 只能为整份特征标空间之和。没有磁项，因为每个固定 $R$ 的 $A_j(R)$ 具有概率 $O_R(p_j)$，其支撑上的归一有界二阶向量的一阶范数趋零，见[谱与稀有部分](../copy/sector.md#谱与稀有部分)。而 $S$ 上的正底向量 $v=\mathbf1_S\Pi 1$ 对 $\mathcal L_S$ 中的非负元素严格正，意即任一非零非负元素和 $v$ 的内积严格正。每个出现的特征标投影是乘子且与 $D_{\rm p}$ 对易，故给 $v$ 的非零正三次投影。三次层单重只允许一个这样的投影，得到
$$
           \boxed{\qquad
                       \mathcal L_S=\mathcal K_\chi,\quad
                \chi\ne1,\qquad
                \mathbf1_{D_{\rm p}\le3}\mathcal K_\chi=\mathbb C v .
           \qquad}                                                   \tag{2}
$$
不同底射线对应不同特征标。这里的荷指 $G$ 的特征标，与原自旋的内部旋转权有别。

## 体积测度的可读部分

固定 (2) 的射线，写 $\mathcal K_\chi=L^2(T,q)$，记 $a$ 为 $v$ 在此图的向量。于是 $a>0$ 于 $T$ 几乎处处。下述 $\mathscr E$ 为 $S$ 上的事件域，取完备化。存在测度 $\rho$ 与 $q|_T$ 等价，使
$$
       \boxed{\qquad
        \mathcal L_S=L^2(S,\mathscr E,\sigma)
                     \simeq L^2(T,\rho),\qquad
          \xi\longleftrightarrow
              \sqrt{d\rho/dq}\,\xi\ \text{于 }L^2(T,q).
       \qquad}                                                       \tag{3}
$$
第一处同构为事件域同构，保持常数的单调极限和所有可测运算。因而体积公式可以逐式搬到 $T$，在 $T$ 上读正向量的平方概率，按 $\rho$ 或在物理图按 $q$ 得到同一个结果。

先用 $v^2\sigma$ 和 $a^2q$。将 $\mathcal L_S$ 中各向量除以 $v$，对应物理向量除以 $a$。在两份有限测度上这是保序、保持常数的等距，且保持绝对值。前一侧的像是闭向量格，故为某事件域 $\mathscr E$ 的完整二阶空间。确实用正部、截幅和二阶极限取各函数的水平指标，指标对有限交并及单调极限闭，再取简单函数即可。两侧的单位区间极点都是指标，故给出保测度的事件域同构。

还要确认原来无限测度的尺度在该子域可见。由[体积恒等式 (1)](../oddgain/volume.md)，对 $0<r<1$，
$$
      \frac1{|B_1|}\int_{B_r} e^{z\cdot P}v\,d^3z\in\mathcal L_S,
              \qquad
      \frac1{|B_1|}\int_{B_r} e^{z\cdot P}v\,d^3z\uparrow1
                                         \quad(r\uparrow1).
$$
限制到单一 $S$ 可用上述偏心球约化。除以 $v$ 得 $1/v$ 为 $\mathscr E$ 可测。将 $v$ 这份可测函数送到 $T$，记为 $\widetilde v$，则 $\rho=(a/\widetilde v)^2q|_T$，正且有限的密度给出 (3)。特别 $v_z=e^{z\cdot P}v$ 在 $T$ 上按 $\rho$ 读取时为非负函数，$|B_1|^{-1}v_z\,d^3z$ 对 $\rho$ 几乎每份记录均为球内概率。这里并未把 $S$ 上无限能量部分的全部事件都认成 $T$ 的事件。
