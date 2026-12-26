# 两排稀疏磁窗的每对长程费用等于可见磁质量

**条件定理，研究推导待复核。** 取三维零场最近邻自由 XY，$0<b_R\le\beta_\chi$，$R m_{\rm ax}(b_R)\to\mu<\infty$。假设临界[标准柱固定端曲率](../insertion/period.md)一致有界。以 $Z_R=e^{i\theta}/v_R$ 为磁密度，测试时乘 $R^{-3}$ 求和，$v_R^2\ge c R^{-3}\sum_{Q_R}G_{b_R}$。例如取临界或当温盒和单位。取一列使磁矩共同收敛，要求极限磁场有非零分离二点。记 $M$ 为[可见磁质量](../mass/limit.md#一个二阶矩与一个层谱检验)，即先取连续极限所得单磁场的谱底。$M\ge\mu$。

## 排列和费用

固定非零非负光滑磁窗 $f$，支在 $h\le t\le h+w,\ |\mathbf x|_\infty\le w$，$h>0$。在 $(t,\mathbf x)$ 坐标上，给定有限中心表 $\mathcal P\subset\mathbb R^2$，令
$$
      B_{\mathcal P}=\prod_{p\in\mathcal P} Z(f(\cdot,\cdot-p)),
       \qquad C_{\mathcal P}(T)
             =\mathbb E[(\Theta B_{\mathcal P})\,\tau_{Te_t}B_{\mathcal P}],
$$
$\Theta$ 为时间反射再复共轭，$\tau$ 为正时间平移。两排的支撑还各有固定端部厚度，$T$ 是两内切口的距离。记 $C(T)=C_{\{0\}}(T)$。每个 $T$ 和每一有限表**先取格距极限**。令 $k=\#\mathcal P\ge1$，中心间距至少 $D$。取
$$
                      F_{\mathcal P}(T)=-\frac{\log C_{\mathcal P}(T)}{kT}.
$$
对任一 $T\to\infty$ 的表族，只要 $\log k=o(T)$，有
$$
 \boxed{\qquad
    \lim_{D\to\infty}\liminf_{T\to\infty}F_{\mathcal P}(T)
     =\lim_{D\to\infty}\limsup_{T\to\infty}F_{\mathcal P}(T)=M .
          \qquad}                                                   \tag{1}
$$
具体以下界和上界分别对所有这类表成立的意义使用。特别允许整体直径 $O_D(T)$，面积阶 $k\asymp_D T^2$，也允许 $T,D$ 同时趋于无穷，或同时换成有限组固定的非负非零窗并逐一镜像。把每窗乘固定正因子不改答案。

当已给 $M=\mu$ 时，(1) 的值即为原格缩放质量。例如可用[一荷谱端保留](../mass/limit.md#一个二阶矩与一个层谱检验)或[临界投影饱和的热侧传递](../radial/purity.md)的相应假设。若 $\mu$ 专指极限磁场的质量，则可直接以 $\mu$ 记 (1) 的值。仅知原格真实质量与全格真空净流的零压阈值相同，不能跳过这里的磁可见性。事实上在 $M>\mu$ 的情形，下面的上盖已排除 (1) 等于 $\mu$。

## 一对和任意多对的上盖

正时间留白给一对正谱表示
$$
                C(T)=\int e^{-TE}\,d\nu_f(E),\quad
                  0<C(0)<\infty,\quad
                  \inf\operatorname{supp}\nu_f=M .               \tag{2}
$$
最后一式也可直接由正窗在固定小盒内有正下界、[轴值压缩与一范数下夹](../../../ising-to-o-n/work/infrared/scale.md)把它与轴二点在 $T+O_f(1)$ 比较。于是 $-\log C(T)/T\to M$。不要求底部原子。

用[复 Wick 配对](../../../ising-to-o-n/work/loop/overlap.md#极点以内)逐位置展开后取连续极限。每条配对都得跨排，两个不同中心间的配对至多为 $C(T)$，由对正时间反射向量各留 $T/2$ 再作空间平移 Cauchy。故
$$
                   C_{\mathcal P}(T)\le k!\, C(T)^k .              \tag{3}
$$
每个固定有限表才使用连续极限，不要求 $k$ 阶磁矩的去格距误差一致。$\log k!/k\le\log k$ 即足够。

## 删至独立柱，先只看固定长度

在同一格距，把各中心横向取整。每一处留一条横截面半径 $\lfloor DR/4\rfloor$、时间无限的自由柱，删断柱侧出边，使这些柱完全独立。对足够大 $D$ 全部对应窗在各自柱内。按[角色的 Ginibre 增边](../../../ising-to-o-n/work/os/cluster.md#分量不等式)，
$$
                  C_{\mathcal P,R}(T)\ge C_{D,R}(T)^k ,
$$
右端为同一自由柱内的一对读数。具体先对每项取格点磁角色，整体中性角色的虚部期望为零，余弦期望对任一铁磁边单调；删边后各柱本来就是独立图。随后以非负系数求和。没有给同号磁乘子的乘积使用正关联。

对每个固定 $t\ge0$，有
$$
 \begin{aligned}
      0\le C_R(t)-C_{D,R}(t)&\le C_f/D
                            &&(D\ge C'_f(1+t)),\\
                     C_{D,R}(0)&\le C_R(0).
 \end{aligned}                                                       \tag{4}
$$
用[核外改变的开迹代价 (3)–(4)](hot.md#核外改变的开迹代价)，把两图都与同一内盒比较。这里磁单位可以随实际温度而变。确实[当温一臂界](../insertion/energy.md#磁板的实场比较)给
$W_{cDR}^2\lesssim X_{b_R}(cDR)/(DR)^3\lesssim v_R^2/D$，其中 $X_b(l)=\sum_{Q_l}G_b$。末式用[两半径预测 (6)](../../../ising-to-o-n/work/continuity/prediction.md#逐点的尺度比较)按二进半径求和，或滑动红外。两点先取在共同内盒中，访问远端的单桥代价至多常数倍此量，保留步列的权在删边后只增。乘两份窗积分即得 (4)。该估计不需要热形变单位。

## 从短柱读数到长柱读数

$C_{D,R}$ 由柱的平稳正转移给出。对固定 $t>0$ 及 $T\ge t$，用整步 $n_t=\lfloor tR\rfloor,\ n_T=\lfloor TR\rfloor$，按正谱 Jensen，
$$
           C_{D,R}(T)\ge C_{D,R}(0)
                 \left(\frac{C_{D,R}(t)}{C_{D,R}(0)}\right)^{n_T/n_t}.
$$
因分母的总次方非正，使用 (4) 并令 $R\to\infty$ 得
$$
          \boxed{\quad
          C_{\mathcal P}(T)^{1/k}
                    \ge C(0)\left(\frac{C(t)-C_f/D}{C(0)}
                                                       \right)^{T/t}
                  \quad}                                            \tag{5}
$$
只需 $D\ge C'_f(1+t)$ 且 $C(t)> C_f/D$。此处无需自由柱本身在格距极限收敛。对固定 $t$ 先增大 $D$，则 (5) 给出 $T\to\infty$ 后的每对费用上界。再使 $D\to\infty$、$t\to\infty$，由 (2) 得 $M$。结合 (3) 证明 (1)。两步不可将 $t$ 一开始就取成 $T$，因为 (4) 的绝对误差一般大于原来指数小的长程读数。

同一证明对有限组窗在 (3) 用固定个 $C_f(T)$ 的最大值，在 (5) 用固定组的最差下界。还可让从属表随 $T$ 改变，不需横向规则网格。在固定 $D$ 上，(5) 本身没有确定体积自由能，参看[面密度的下界](sheet.md)。
