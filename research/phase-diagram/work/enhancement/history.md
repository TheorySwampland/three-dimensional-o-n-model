# 真实两平面内普通增长历史同时控制二荷

研究推导，待复核。取[四分量真实无序带 (A)](interior.md#结论)，真实活动角律在 $0<q<q_*$ 的好参数上读取。写
$$
 G(x)=E[P_0\bar P_x],\qquad K(x)=E[P_0^2\bar P_x^2],
 \quad g_R=G(Re_1),\quad b_R=\sqrt{K(Re_1)},\quad
 X_R=\sum_{x\in Q_R}G(x),\quad u_R=X_R/R^3,\quad d_R=b_R/g_R .
$$
以下以最大范数计位置距离。取 $0<\tau<1$，$R$ 是二进半径，普通增长历史条件指
$$
          X_t/X_R\le C_0(t/R)^{1+\tau}\qquad(1\le t\le R).          \tag{H}
$$
所有比较允许读常数及固定几何。若 $X_R/R^{1+\tau}$ 为二进历史纪录，调整 $C_0$ 即有 (H)。

## 结论

在每一处 (H) 有
$$
 \boxed{\qquad
     g_R\asymp u_R,\qquad
     b_t\lesssim(R/t)^{3-\tau} b_R \quad(1\le t\le R).
      \qquad}                                                       \tag{1}
$$
于是 $g,b$ 在 $R$ 的任意固定倍率均上下可比于各自原值。在两处满足 (H) 的半径 $s\le R$ 上，有
$$
                 c(s/R)d_s\le d_R\le C d_s .                        \tag{2}
$$

取[严格上幂](seal.md#结论)给定的 $\epsilon>0$，使 $G(x)\lesssim(1+|x|)^{-1-\epsilon}$，将 $\tau$ 固定于 $(0,\min(\epsilon,1/4))$。这时有以下任意四点的同号估计。在任一 $B<\infty$ 固定、$R$ 满足 (H)、$x,x',y,y'\in Q_{BR}$ 且任一正端到任一负端均至少 $R/B$ 时，记
$$
       l=1+|x-x'|,\quad m=1+|y-y'|,\qquad
       t_R(j)=\min(j,1/d_R).
$$
则
$$
 \boxed{\quad
   E[P_x P_{x'}\bar P_y\bar P_{y'}]
                \lesssim_B b_R^2\, t_R(l)t_R(m).
             \quad}                                                \tag{3}
$$
这里成团的两枚腿可以重合。条件是通常磁盒和的一端历史，没要求普通、二荷在每个格距同时有固定倍率的下界。后续[四点的条件正矩](quartet.md)将用到 $l,m$ 的一次幂。

## 适用于两块不等强的格点输入

下面说明如何在本模型使用另一单元[两荷纪录的原格推论](../../../ising-to-o-n/work/non-gaussianity/twoplane/regular.md#结论)。该页的 $C$ 中各枚标签保留半径，同点异号也不约去，这里照此办理。

1. [带背景的四标签与多标签交换](../../../ising-to-o-n/work/large-charge/labelexchange.md#三角不等式)只须改动定位到三分量的步骤。用其中的 $r_x,d_x$ 表示局部线段半径和方向后，纵向耦合为 $(\beta-q)r_x r_y d_x\cdot d_y$，绝对值仍至多为平面耦合 $\beta r_xr_y$，所以该页的全部交换适用。[有向反平均值 (1)](../../../ising-to-o-n/work/non-gaussianity/schur/report.md#结论)的定向作用假设亦包含这个模型。
2. 真实两点 $G,K$ 非负，[轴向预测](mirror.md#放大固定倍数)给 $g_S\lesssim(r/S)g_r$ 于 $S\ge r$，邻域固定倍率盒和上下可比可用非负性与二阶三角。用最大坐标的过点或格间反射，$G(z)\le g_{|z|},\ K(z)\le b_{|z|}^2$。需要 $G$ 的一范数位置下界时，改用[定量旋转 (2)](interior.md#结论)及同处的下幂，得 $G(z)\gtrsim g_{|z|_1}$。轴向不增和对数凸由正转移给出。对于 $b$ 只需轴附近的局部反射差，不要求旋转相对误差。在轴向固定倍数比较可用处，关于三条独立的反射方向，分别将一阶格差放在正转移的空带内，故一步至多付 $C b_R^2/R$，见[同点重复荷的格差](../../../ising-to-o-n/work/infrared/multiple.md)。上面均使用真实[活动极限的反射](interior.md#空间位置)。
3. [单链的有序标记 (3)–(4)](../../../ising-to-o-n/work/large-charge/orderhit.md#单链的次序恒等式)继续用球面实标签和 $N=4$ 的配对分母。刻意保留真空中两种被动颜色和各自的边权。沿被标链的任何变色都只在 $X,Y$ 间作，边强始终是 $\beta$。故一次标记的 $H_{uv}(x)/8$、有序二访恒等式和多标记上盖不变，$H_{uv}(x)=E[P_x^2\bar P_u\bar P_v]$。同样，[一访矩阵](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#一访的矩阵)所用有号实场协方差估计按[标记的实路](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)取标量 $\beta$ 即可。两条活动色臂上的改色均保权。

于是固定 $3/2<\rho<3$，记 $B(s)=\max_{j\le s}(j/s)^\rho b_j$。上述第一、二项给[逐腿估计](../../../ising-to-o-n/work/non-gaussianity/twoplane/envelope.md)及二荷纪录处的固定倍率比较。再加入第三项即得[一访的远端壳平均](../../../ising-to-o-n/work/non-gaussianity/twoplane/average.md)，因为该处只在一条真链内作奇数次标记。按[四盒交换及二访](../../../ising-to-o-n/work/non-gaussianity/twoplane/regular.md#只用带标签交换取得四盒差)，若 $B(s)\lesssim b_s$，则
$$
 g_s\asymp u_s,\qquad d_s\lesssim B(t)/g_t\quad(t\le s),\qquad
              H_{UU}(0)\gtrsim b_s g_s ,                            \tag{4}
$$
其中 $U$ 是 $c s\le |z|\le C s$ 上的均匀概率，$0<c<C$ 只读所给参数。四盒的普通二点和二荷位置下界均可用上述轴附近格差。由所引一访上盖，同样有 $H_{ij}(0)\lesssim g_s b_s$ 若 $|i|,|j|$ 在 $s$ 的固定比例正紧段。这里不用对数预算，也不需要任意耗尽下的自由链比较。

## 两点行列式在两块不等强时不平方

对任何四点和非负窗，
$$
  \left|G_{ac}G_{bd}-G_{ad}G_{bc}\right|
                   \le E[P_a P_b\bar P_c\bar P_d] .                 \tag{5}
$$
直接改用[三、四分量的未平方行列式 (1)](../../../ising-to-o-n/work/non-gaussianity/newton/minor.md#三个分组的真腿-gram-阵)。真腿 Gram 阵只要余块为圆周，余块的边强可不同。所用正交轴间的上盖也成立。事实上改用 $(X,Z)$ 及 $(Y,W)$ 两块，固定前块的半径后两个角图条件独立，作用各自的角差和角和的余弦系数均非负。两个 $X$ 磁腿乘积的条件均值随该半径增，两个 $Y$ 磁腿乘积的条件均值随之减。两块格条件同[横向二点 (7)](cross.md#两头相距时的单点界)的证明。因此 $4 E[X_aX_b Y_cY_d]\le G_{ab}G_{cd}$。剩余代数仅用 $X,Y$ 平面内旋转反射，得 (5)。

现在假设 $B(s)\lesssim b_s,\ s\le R,\ u_R\lesssim g_R$。证明
$$
                                d_R\gtrsim (s/R)d_s .               \tag{6}
$$
只列出这一对尺度的做法，无需中间步。令 $W,F$ 分别为 $10R e_2$ 及 $2R e_1$ 的小固定比例盒上的均匀概率，背景取 $+0,-W$，
$$
             A(i,j)=E[P_0 P_i\bar P_W\bar P_j]/G(0,W).
$$
取 (4) 的内壳 $S$ 及其权 $U$。由[真根弱腿 (6)](../../../ising-to-o-n/work/non-gaussianity/reconnect/product.md#任意两尺度的二荷下界)及 (4)，
$$
       A(0,U)\ge H_{UU}(0)/(2G(0,U))\gtrsim b_s .
$$
这条弱腿式也可直接由固定 $0$ 的一访矩阵半正定性取得。又 $\sup_{i\in S}\sum_{j\in S}A(i,j)\lesssim |S|g_s$，只须用带背景的普通配对。设 $s/R$ 小于充分小固定常数。对每个 $i\in S$，(5) 给
$$
       A(i,F)\ge \operatorname{Av}_{j\in F}
           |G(i,j)-G(0,j)G(i,W)/G(0,W)|\gtrsim (s/R)g_R .          \tag{7}
$$
这里 $j\in F$ 指支撑。末步为[厚壳起步 (4)](../../../ising-to-o-n/work/non-gaussianity/newton/relay.md#厚壳起步也可走长步)的未平方估计。若不然可取 $s/R\to0$，$i/s\to v\ne0$。按 $R$ 缩放的核在穿孔紧集上除以 $g_R$ 有一致的一阶格差收敛子列，极限是正径向实解析函数。具体地，值的方向比较用[真实二点](interior.md#空间位置)，任一固定阶格差一致上盖用跨固定比例空带的正压缩及反射范数，在轴或面对角反射方向上各步都产生 $O(1/R)$。在每个穿孔小邻域可取三条可分离方向作实基，不需整域拓扑；轴上沿法向的极限由非负谱解析，且按轴向预测在无穷远趋零。在 $F$ 的正比例开盒上，(7) 的差除以 $(s/R)g_R$ 趋于 $-v\cdot\nabla G_*(z)-\omega G_*(z)$，$\omega$ 是 $[G(i,W)/G(0,W)-1] R/s$ 的一个有界聚点。若其恒零，按径向性及开盒中方向可变，$G_*$ 只能恒定，矛盾。

在有向反平均值中给中间点速率 $\mathbf1_S(i)/A(i,F)$，按[有向的约分 (4)](../../../ising-to-o-n/work/non-gaussianity/newton/directed.md#用有向反平均值约分)得到 $A(0,F)\gtrsim (s/R)g_R b_s/g_s$。按第一、二坐标和等于 $R$ 的镜面用反射 Cauchy，原点一侧费用至多 $b_R$，另一侧平方费用至多 $C g_R^2$。故 $A(0,F)\lesssim b_R$。这给 (6)，$s/R$ 有固定下界时用内端二荷及普通固定倍率比较补齐。

在 (H) 下，删去足够小的内盒再用轴向对数凸即有 $u_R\asymp g_R$，且 $g_s/g_R\lesssim (R/s)^{2-\tau}$。在二进 $s\le R$ 上最大化 $s^{3-\tau}b_s$，故 $s$ 满足 (4) 的假定，$\rho=3-\tau$。在 (6) 使用上述 $g_s/g_R$ 上盖，即得 (1) 的二荷项。然后 (4)、(6) 给出 (2)。

## 任意小团的费用

先在两处二荷纪录 $s,t\le c_B R$ 上使用[合腿与两团 (1)、(2)、(5)](../../../ising-to-o-n/work/non-gaussianity/onset/fuse.md#两个方向)。该处有限图输入正是前两节所列的有向反平均值、四标签交换、厚壳和一访矩阵。应用在相距至少 $R/B$ 的两对同号腿上，外端到内端的普通二点沿所需小盒有固定倍比较，由 $u_R\asymp g_R$。所以该文 (6) 给
$$
     E[P_xP_{x'}\bar P_y\bar P_{y'}]\lesssim b_R^2/(d_s d_t)
                          \qquad (l\le s,\ m\le t).
$$
这里可将外记录半径 $R$ 降低一个依 $B$ 固定的二进倍率，(1) 仍给统一纪录条件。在只给一团 $m\le t$ 时有
$$
       E[P_xP_{x'}\bar P_y\bar P_{y'}]\lesssim g_R b_R/d_t .
$$
确实若两正端可用同一坐标或面对角格面与两负端分开，四个点的面距均至少 $c'_B R$，则在此面作反射 Cauchy。正侧的反射平方至多 $C_B g_R^2$，负侧的反射平方按前式至多 $C_B b_R^2/d_t^2$，采用小一些的 $c_B$ 即可。一般取 $y$ 为原点，以 $F(x,x')$ 记该四点。按四标签三角，以 $-y$ 为背景，$x,x',v$ 三枚正标签和 $-y'$ 另一枚负标签，得
$$
       F(x,x') G(v,y)
             \le 2F(x,v)G(x',y)+2F(x',v)G(x,y) .
$$
分别在 $x,x'$ 最大坐标的同向轴上取距 $y$ 为 $\lfloor R/(2B)\rfloor$ 的辅助点，再用正交轴连接这两点；若为相反两点，可经第三个轴点。每一相邻对连同原来的两负端都可如此反射，且沿用的普通核各自与 $g_R$ 可比。有限步合并即得所述单团界。没有小团时用两对普通二点给上界 $C g_R^2$。

尚需把任意小团送到合适的二荷纪录。给定足够大的整数 $j$，在 $h\le Cj^2$ 的二进半径上取 $X_h/h^{1+\tau}$ 的最大点 $s$。由[三半下界](cut.md#被动减键的净流割与三半幂倒数可和)及[严格上幂](seal.md#结论)，在最右点该量至少为 $c j^{1-2\tau}$，而在 $h\le j$ 至多 $C j^{1-\epsilon-\tau}$。故 $j\le s\le Cj^2$ 且 $s$ 满足 (H)。其二荷纪录性质来自 (1)，且 $d_s\gtrsim s g_s/\log^3(2s)$ 由[真窗下界](donor.md#结论)。为了无对数地得到 $d_s^{-1}\lesssim j$，可在选取 $s$ 时将 $Cj^2$ 改为 $Cj^{2-\delta}$，$\delta>0$ 足够小使 $(2-\delta)(1/2-\tau)>1-\epsilon-\tau$。这样 $d_s^{-1}\lesssim s^{1/2}\log^3(2s)\lesssim j$。常数个小 $j$ 用任一足够大但固定的纪录。

只在 $j\le 1/d_R$ 时需选纪录，此时 $j\lesssim R^{1/2}\log^3(2R)$，所以 $Cj^{2-\delta}\le c_B R$ 于大 $R$ 成立。对两处宽度各作这个选择，合并双团、单团和无团上盖即得 (3)。
