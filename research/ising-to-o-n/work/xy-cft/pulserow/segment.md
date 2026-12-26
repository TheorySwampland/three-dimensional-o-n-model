# 等末端片段的共同标架与中间对偶

**研究推导，待复核。** 取[运动臂和整管](../armmotion/tube.md)的物理场网和记号、[所有有肩轨道的带帽对偶](capped.md)、[有界臂的局部上盖 (12)](../screening/rail.md#测量端另含远离标记点的有限臂)、[相对闭性的传递](complement.md#有限费用传递相对闭性)。最后一节还用到[全部接触费有限](../armmotion/finite.md)。对照 [Ising 中间形状的识别](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Pulse/Variation/Segments.lean#L56)。

## 固定两只圆盘

直径 $a=2R$，$W(y)=\sqrt{y(a-y)}$。用 $(q,x,v)=(z-t,x,z+t)$，时间零面第一只盘心为 $(0,R)$，运动
$$
                  M(s,b,c)(q,x,v)
                       =(q,\ x+s+(R-q)b,\ v+2bx+(R-q)b^2+c).
$$
固定步长、静肩和严格速度。取两个等末端的非空片段 $p,p'$，即末端的 $M_p=M_{p'}$，以及放置 $w=lpr$，使整词水平。此处记 $\ell_u,b_u,c_u$ 为任意词 $u$ 的末端参数，$M_u=M(\ell_u,b_u,c_u)$。$w'=lp'r$ 也水平，长度同为 $L$。写
$$
     e_u(y)=\ell_u+(R-y)b_u,\qquad
     m(y)=e_l(y),\quad n(y)=e_{lp}(y)=m(y)+e_p(y).
$$
$\ell_u>0$ 时 $e_u(y)>0$ 于整个闭带 $0\le y\le a$，由严格速度。三块的投影分别为
$$
 \begin{aligned}
    &-W(y)<x<m(y)-W(y),\\
    &m(y)-W(y)<x<n(y)+W(y),\\
    &n(y)+W(y)<x<L+W(y),\qquad 0<y<a.
 \end{aligned}                                                      \tag{1}
$$
对应左臂 $L_0=M_l L(l)$、中段、右臂 $R_0=M_{lp} R(r)$，其中 $L(\cdot),R(\cdot)$ 用[运动臂 (4)](../armmotion/tube.md#任意字的两种读法)。左右臂允许为空，代数取标量。另记 $Z_0=L_0\vee R_0$，起终盘 $\Delta_0=M_l\mathcal D_R,\Delta_1=M_{lp}\mathcal D_R$。作用在代数上指相应真空酉共轭。

先取实际形状 $p$。在第一个标记盘的坐标，左侧用 $l$ 的反向前缘图，右侧用 $pr$ 的正向前缘图，盘上取水平图。按[前缘严格图 (1)–(3)](../armmotion/tube.md#移动前缘的图)拼好，再用 $M_l$ 搬到全词坐标。则两轨、初末水平尾部、(1) 的全部边界及起终两盘的相应半圆都在同一严格类空图上。左侧越过第一整词端点后的延拓正好为水平，因为反向全过程的末端运动为 $M_l^{-1}$；右侧尾部用 $w$ 水平。此法同时放下第一个标记盘的左半圆和第二个标记盘的右半圆，不需正向前缘图也扫过逆向半圆。

## 中段形状

在标记盘自己的坐标，用上、下两份函数 $j_+,j_-$，横坐标范围分别为 $0\le x\le e_p(0),\,0\le x\le e_p(a)$。上轨高度取 $j_+$，下轨高度为 $a-j_-$。实际形状记作 $j(p)$，即在该段内
$$
     j_+(s+Rb(s))=c(s)+Rb(s)^2,\qquad
     j_-(s-Rb(s))=-c(s)+Rb(s)^2 .
$$
$j(p),j(p')$ 在两段的各自端点邻域相同。确实开头静肩使 $b,c$ 固定为零，末静肩上 $b$ 为末值，$c$ 按末值和斜率 $2b$ 唯一确定。这里即使一词为单独的直段也成立。

允许 $j$ 为有界 Lipschitz 的一对函数，与这两段在两头邻域相同，并满足 $j\le j(p)$ 或 $j\le j(p')$，均按两项逐点比较。把标记内的轨点 $(0,x,j_+(x))$、$(a,x,a-j_-(x))$ 经 $M_l$ 搬入全词，外侧轨点仍取 $w$ 原值。得到有肩轨道 $i(j)$。其外侧与取 $w'$ 相同，由运动群律及相同末端即可。任一允许形状都由其一实际形状把上轨向下、下轨向上推得，因此轨道间隙不减，仍严格为正。两端外部代数记 $U_j,V_j$，固定尾代数记 $Z$，全带帽代数记 $D_j$。由[带帽对偶](capped.md)
$$
                        D_j' = U_j\vee V_j\vee Z .                  \tag{2}
$$

定义 $A_j$ 为 (1) 中段开片连同其边界数据所定的[严格类空开区域](../armmotion/tube.md#由边界确定的开区)的物理代数。边界中两道半圆固定，两条光边按刚才的 $j$ 读取。故 $M_l^{-1}A_j$ 只依赖 $j$ 及共同终点，**不依赖两条外臂**。有
$$
 \begin{gathered}
        [A_j,Z_0]=0,\qquad
      \Delta_0,\Delta_1\subset A_j,\qquad
        A_j\vee Z_0=D_j .                                           \tag{3}
 \end{gathered}
$$

证明时从上盖的那一份实际图出发，只保留两轨、整尾与 (1) 的半圆边界。换掉所改的两段光边。仍可同时延为严格类空图。理由是同一光面内横向距离平方就是类空间隔平方，轨的 Lipschitz 常数有限。与其它固定点及另一轨比较，点间隔平方只会增大，因固定点的 $q$ 坐标在 $[0,a]$ 内，而改动处在两端。改动闭支撑与相邻半圆和其它未动的外段端点均正离，限制在紧集后可取共同严格斜率。远处的尾点按横向距离直接得同一结论。用小于一的时间 Lipschitz 常数延拓到整空间即可。以 $(x,q)$ 读取所得图，因为对每个 $x$，$z\mapsto z-t(x,z)$ 严格递增且映满实轴。于是[影子分离和移动圆缝](../armmotion/tube.md#由边界确定的开区)及[带帽区域的识别 (5)](../armmotion/tube.md#水平字的带帽轨道)原样适用，得 (3) 中的对易及重接。中段区域随两侧 $j$ 降低而扩大，直接在每个 $0<q<a$ 的点检查它和边界的间隔即可。实际中段含起终盘，由[运动拼接 (4)](../armmotion/tube.md#任意字的两种读法)，故所有允许形状都含两盘。

在使用局部信息时，还须两只臂的**整个开区域闭包**同中段光边的每一个内点严格类空。这是[Ising 的标记横坐标分离](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Pulse/Variation/ArmClear.lean#L74)的同一事实。先看紧性。每只臂的 $(x,q)$ 投影有界，且在 $q$ 接近零时，它到 $q=0$ 边界横段的横向距离至多 $C\sqrt q$，由 (1) 即知。代入该边界的严格类空不等式得 $v$ 有下界。同理在 $q=a$ 边用 $C\sqrt{a-q}$ 得 $v$ 有上界。另一端远离相应光面时相同估计直接给出，故闭包紧。任一标记内点在严格图上且不在外臂投影闭包中。臂内点在整张图上的因果影都在相应开片。因而臂闭包的点也不能同所取标记点因果相连。若为严格时间状则直接违反；若恰为光状而非同点，在图上将标记点的空间坐标向该臂点的空间坐标移极小距离，时间变化严格小于此距离，遂得到同样的矛盾。同点由投影排除。故也在每个紧内标记段上有一致的严格余量。

## 从两盘分别传递

记
$$
   \widehat A_j=(D_j'\vee Z_0)',\qquad
   F(A)=c(\Delta_0,A;L_0)+c(\Delta_1,A\vee L_0;R_0).
$$
只在 $A$ 含两盘且与两臂对易时使用。由 (3) 有 $A_j\subset\widehat A_j$。以下得
$$
             \boxed{\quad A_j=\widehat A_j,\qquad F(A_j)<\infty .\quad} \tag{4}
$$

先看一般判据。若 $F(A)<\infty$ 且 $A\vee Z_0=D_j$，则 $A=\widehat A_j$。事实上 $\Delta_0$ 对 $L_0$ 相对闭，即 $\Delta_0=(\Delta_0\vee L_0)\cap L_0'$，由[初盘的拼接 (6)](../armmotion/tube.md#同一圆盘外去掉一臂)在其自身坐标取一次对易子。第一项有限，故由[单向对偶 (2) 及相对闭性传递 (5)](complement.md#有限费用传递相对闭性)，
$$
                      A=(A\vee L_0)\cap L_0'.
$$
对第二只盘和右臂，第二项同样给 $A\vee L_0=D_j\cap R_0'$。结合得所求。空臂时相应等式自动成立，其余情形均有开集循环及[共同矩阵逼近](physical.md#开区中的共同有限输出)。

对实际 $j(p)$，$F(A_{j(p)})=d(l,p)+d(lp,r)$，由[两种读法 (4)](../armmotion/tube.md#任意字的两种读法)及两次切口的标架变换，这里第一次用了对称性。故由有限接触输入得 (4)，$j(p')$ 同理。对一般 $j$，取上盖的实际形状 $n$，故 $j\le n$。先改变一边、再改另一边。令 $j\le m$ 为其中一步，$U_j\subset U_m$ 为运动外部，$B$ 为不变外部连同尾部。若动下边可先反射。由 (2)
$$
              \widehat A_j=(U_j\vee B\vee Z_0)',\qquad
              \widehat A_m=(U_m\vee B\vee Z_0)' .
$$
[单向对偶 (2)](complement.md#从辅助槽返回原测试代数)及[测试端分解 (3)](../armmotion/balance.md#增加一片对易代数时的恒等式)给
$$
 \begin{aligned}
         c(\widehat A_m,\widehat A_j;Z_0)
           &\le c(U_j\vee B,U_m\vee B;Z_0)\\
           &\le c(U_j,U_m;B\vee Z_0)<\infty .
 \end{aligned}                                                      \tag{5}
$$
末步用[加上有界臂后的单侧费用 (12)](../screening/rail.md#测量端另含远离标记点的有限臂)。改动支撑在开标记区间的紧内，上一节已核对其每点与固定臂闭包的严格分离，对最大的轨道 $m$ 作有限覆盖即可。两个步骤所取轨道都不超过同一实际形状。

按两种链式公式，
$$
                F(\widehat A_j)
                   =F(\widehat A_n)+c(\widehat A_n,\widehat A_j;Z_0).
$$
右边由 (5) 和实际形状的结果有限。由包含得 $F(A_j)\le F(\widehat A_j)$，应用一般判据即得 (4)。因此可把 (3) 和 (4) 作为同一份几何开区的两道精确对偶，而无需对非水平的中段另假定 Haag 对偶。
