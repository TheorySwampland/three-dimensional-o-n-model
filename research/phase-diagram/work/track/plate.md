# 全球面整数切口与方窗的单位速度

研究推导，待复核。沿用[真实整面](layer.md)的假设，写 $A$ 为整面一步，$H=-\log A$ 用原格步作单位。这里对原单元[八点量子图](../../../ising-to-o-n/work/xy-cft/modular/quantum.md)至[方窗补因子的单位速度](../../../ising-to-o-n/work/xy-cft/action/unit.md#原格结论)给出变更及适用理由。所有空间方向同耦合，内部坐标的两块可以不同。

## 结论

固定 $0<\nu<1$。存在常数 $\epsilon,\sigma,\lambda,c>0$，对 $Q_{\epsilon R}$ 内任意整面量子收缩 $W$ 及 $Q_R$ 的补因子与任意辅助上的联合收缩 $Y$ 有
$$
 \sup_{|u|\le1-\nu}
 \left\| P_\lambda
   \left[\int \sqrt{\sigma R/\pi}\,e^{-\sigma R(u-v)^2}
           e^{ivRH} W e^{-ivRH}\,dv,Y\right] P_\lambda\right\|
                          \le e^{-cR},\qquad
                     P_\lambda=1_{[0,\lambda]}(H).                    \tag{1}
$$
$Q$ 此处为平面方窗，$R$ 充分大。经过有限能量压缩，任一物理半径的窗口都有这个传播速度。这里 $W,Y$ 允许读被动分量。

## 插入和横向板

在整层内，$x,z$ 分别为有限区 $D$ 和余部，$x_+$ 为下一层在 $D$ 的自旋。写 $B$ 为全体水平边指数之和，差分只读改动边。$Y$ 先取为球面多项式的有限秩核。配给普通读数
$$
        \int Y(x,u)\exp\left\{\tfrac12[B(u,z)-B(x,z)]
                    +\sum_{i\in D}(u_i-x_i)^{\mathsf T}D_0 x_{+,i}
                 \right\}\,dm^D(u),                                  \tag{2}
$$
$m$ 为球面概率。由[整层 Markov](layer.md#整面和一步转移)，分别给定 $(u,z),(x,z)$ 的正时间条件律之比即 (2) 内的指数因子乘 $\sqrt{p(x\mid z)/p(u\mid z)}$。因为两侧导数的积由 DLR 决定，除掉两侧相应指数后两份独立正变量之积恒定，反射使两份同值。故 (2) 在平方根表示中正好插入 $Y$。在周期图上这由改写入、出变量直接成立。

法向反射共轭后交换两份变量即得伴随，切向反射作酉换标。同一时间不邻的几个切口可以相乘。同一法向的闭合图在正交周期上按实际转移的 Schatten Hölder 只付空图配分及各算子范数。因而[横向整板](../../../ising-to-o-n/work/xy-cft/energy/plane.md#横向板只付原算子范数)及其贴面 Gram 式成立。具体地，横向板 $B_Y$ 先在有限横截面，沿板端交替对接成 $\operatorname{Tr}(B_Y^* B_Y)^m$，空板归一后由上述同法向估计，取 $2m$ 次根并送 $m\to\infty$。接着用[无穷柱的共同极限](layer.md#参考律和无穷柱)和有限支撑强逼近。贴面式用过边实 Gram 及自由盒极限。余部全部量子算子的有限支撑强逼近用整面尾平凡。以上均先固定支撑，算子范数界在撤消多项式投影后保持，未对 (2) 取与秩一致的上确界。

## 两组有号时间多项式

第一组为小周期上的局部插入。按[斜板](../../../ising-to-o-n/work/xy-cft/energy/slab.md)和[量子八点的斜板 (2)](../../../ising-to-o-n/work/xy-cft/modular/quantum.md#一枚记录的斜板)，隔开的量子槽在同一斜板作反射幂迹。法向互换只来自相同的空间格轴置换，闭合时按原法向分板再作一次反射，只剩同法向图。所有空步按谱顶归一，[固定比例热迹](thermal.md#热迹)同时控制正交与斜向空图。故原证明的两种板界 $e^{o(d)}$ 均满足。以下的[周期谱图](../../../ising-to-o-n/work/xy-cft/modular/periodic.md)、[多变量延拓](../../../ising-to-o-n/work/xy-cft/modular/many.md)、[共同八槽](../../../ising-to-o-n/work/xy-cft/modular/array.md)和[同层取样](../../../ising-to-o-n/work/xy-cft/modular/touch.md)只用该板界、两半步的正谱、交换两个空间格轴及插值。谱斜率提高在[整层谱锥](layer.md#谱和连续场)所列的两种法向证明中同样成立。因而对任意指定 $\nu$，支撑比例取小后有八点相对时间图及其同层取样结论。此处八个记录各自作量子切口，不在它们之间贯穿辅助。

第二组需在全补因子上消去外侧记录。原单元的变分证明所用空图费用以下列次序供给。

* [柱的三种迹](corner.md#交换四张角柱的接法)和[被压缩的热迹](corner.md#沿时间的热迹)分别供给 $O(b)+o(d)$ 的角端费用及固定比例的 $o(d)$ 热余量。[矩形在两个时间端分半](../../../ising-to-o-n/work/xy-cft/intersect/time.md)只调用正整数热幂、虚指标的实伴随及这两项界。一般半步通过奇异值展开，不在虚指标上作边概率比较。
* [三角扇区 (2)](sector.md)及[实 Gram 绝对和](corner.md#有限正则盖)代入[空面与时间两端联合分开](../../../ising-to-o-n/work/xy-cft/intersect/join.md)。最后一层补边的逆权每边至多 $e^\beta$。前面各段先用迹范数展开，两个张量分量分别付单位 Hilbert–Schmidt 范数，部分迹仍为收缩。故保留该文的 $C_q b+o(d)$ 损失，这里的下标为固定段数参数。短边 $b$ 与 $d$ 的比例在其后才取小。
* [镜像配平](../../../ising-to-o-n/work/xy-cft/equality/balance.md)、[矩形热分解](../../../ising-to-o-n/work/xy-cft/equality/thermal.md)和[四个镜像孔](../../../ising-to-o-n/work/xy-cft/equality/four.md)的优化只用正迹类、反射换标及前两项。实 Gram 空间可以有冗余坐标，有限维小正扰动和实投影在每个固定尺寸撤掉。沿时间和窄边[伸长](../../../ising-to-o-n/work/xy-cft/equality/extend.md)时，空图归一由[周期压强](thermal.md#结论)提供。内柱的[量子切口消去](../../../ising-to-o-n/work/xy-cft/equality/probe.md#量子切口)用上一组的图。
* 据此在[开口时间段](../../../ising-to-o-n/work/xy-cft/action/defect.md#只切开一个时间段)先取有限外支撑和有限辅助。内外两份张量用同文 (2) 分开，外侧删去 $Y$ 后仅余局部空缺，可作小格棋盘。所用实测试是有限种固定支撑的核，周期态趋于全格态用有限窗的 DLR 密度收敛，横向大小可依外支撑。界对它无关，故可取整个补因子和任意辅助。保留原证明对两次序多项式的消去，外侧辅助未进入前述八槽。

最后在[有界宽的共同复时间](../../../ising-to-o-n/work/xy-cft/action/unit.md#有界宽的共同复时间)上对八槽[一起取样](../../../ising-to-o-n/work/xy-cft/action/sample.md)，按该处的低能截断和实时间高斯积分得 (1)。原格谱顶与真空归一的比较只用热迹。没有对任意真实外自旋边界假定铁磁关联。
