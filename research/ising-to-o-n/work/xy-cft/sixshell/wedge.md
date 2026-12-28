# 折片漏棱时内外任意真磁记录的局部条件信息

**研究推导，待复核。** 取[分离缺口 (1)](../extended/segmentlaw.md#固定缺口外的一个离散变量)的普通磁真空，$D$ 为一张含折棱的相对开矩形片组，$L$ 为一段紧内折棱。写
$$
       \mathcal Z = \bigvee_{A\Subset D\setminus L}\mathcal G_A .
$$
用[原角投影的夹逼 (3)](../extended/netgerm.md#夹逼)，$A$ 可沿正则片从内穷竭。$D$ 可取[局部分类 (2)](../extended/localclass.md#局部分类)的折片，$\mathcal Z$ 即其中的 $\mathcal D^-$。

## 结论

在 $L$ 上取 $o$，其半宽 $a$ 的邻域内 $D$ 是直角折片。用物理单位，$0<r<a/1000$。记
$$
        \mathcal V_1=\mathcal M(Q_r(o)^\circ\cap V),\qquad
        \mathcal V_2=\mathcal M(Q_r(o)^\circ\cap V'),
$$
$V,V'$ 是直角内侧、外侧的开区，$\mathcal M$ 用全部体磁记录。对伸缩不动磁聚点，任一 $b<\Delta_2$，
$$
   \boxed{\begin{aligned}
         I(\mathcal V_1:\mathcal V_2\mid\mathcal Z)
                                           &\le C_b(r/a)^b,\\
       E|\operatorname{Cov}(f,g\mid\mathcal Z)|
                                           &\le C_b(r/a)^b ,
   \end{aligned}}                                                    \tag{1}
$$
其中 $|f|,|g|\le1$ 分别可读 $\mathcal V_i\vee\mathcal Z$。常数对共同的 $a$ 和片数组合上界一致。[二荷能量 (1)](../pairball/charge.md#结论)给 $\Delta_2>1$。一般磁聚点仍可用某个统一的 $b>1$。两者均不要求观测支撑到折片留出给定的正比例余量。

特别地，如有限变量 $h$ 可由两侧分别连同 $\mathcal Z$ 读出，则
$$
                      H(h\mid\mathcal Z)\le C_b(r/a)^b .             \tag{2}
$$
这是 (1) 的第一行对两端各取 $h$，不依赖其值域大小。这个式子可按长 $O(r)$ 的小段在整条棱上求和。

## 两个不同位置的单侧分隔

取格距 $1/n$，本节至下一节用格单位 $R=\lfloor rn\rfloor$。在 $D$ 的正则内缩片中沿 $L$ 留物理宽度 $s$ 的空隙，其它部分真角合称 $Z$。可使 $Q_{\lfloor an/2\rfloor}$ 内只缺线带，各次矩形数有共同上界。沿正则几何使用[漏线分隔](fan.md#结论)的 $\mathrm{Ls}$。两组终端 $P_1,P_2$ 是 $Q_R$ 内各自开侧的白表，点精度乘 $X_R$ 可达任意固定的 $T$。允许各自取私有通道以及按 $Z$ 决定。以下先固定 $T$ 而上盖不含 $T$。

在 $V$ 内半径 $1.2R$ 至 $1.8R$ 间给出 $Y$，在 $V'$ 内半径 $2.4R$ 至 $3.6R$ 间给出 $Y'$。对第一张表用[单侧分隔 (1)](fan.md#结论)，再对另一侧按格尺度 $2R$ 用同一定理，以整张 $Y$ 作新对端。各自逐点精度至多 $C M/X_R$，可使任意预定 $K>0$ 下
$$
   \mathop{\mathrm{Ls}}\Big[
       I(P_1:P_2\mid Z,Y)+ I(P_2:Y\mid Z,Y')\Big]
                                            \le C_K M^{-K}.         \tag{3}
$$
$M$ 充分大。两项分别选取，第二次可使用已选的第一张表的位置及精度。链式先把 $Y$ 加到第一端，再在 $I(Y:P_2\mid Z)$ 中把 $Y'$ 加到第二端，得
$$
      I(P_1:P_2\mid Z)\le I(Y:Y'\mid Z)+\text{式 (3) 方括号}.
$$

取 $|f|,|g|\le1$ 为各终端和 $Z$ 的函数。记两表精度 $u_i,v_j$，将精度各乘 $t,w\in[0,1]$。以 $\operatorname{Cov}_t$ 表给定 $Z$ 和第一张当前表的条件协方差，$\operatorname{Cov}_{tw}$ 再给第二张当前表。记
$$
  A_i=\operatorname{Cov}_t(f,s_i),\quad
  B_j=\operatorname{Cov}_{tw}(g,s_j),\quad
  C_{ij}=\operatorname{Cov}_{tw}(s_i,s_j).
$$
[双白表微分及条件均值等距 (4)–(7)](../mask/buffer.md#白表与一条协方差恒等式)给
$$
 \begin{aligned}
   2I(Y:Y'\mid Z)&=\int_{[0,1]^2}\sum_{ij}u_i v_j E|C_{ij}|^2\,dt\,dw,\\
   E|\operatorname{Cov}(f,g\mid Z)|
   &\le e+\int_{[0,1]^2}\sum_{ij}u_i v_j E[|A_i|\,|C_{ij}|\,|B_j|]\,dt\,dw ,
 \end{aligned}                                                       \tag{4}
$$
$\mathrm{Ls}\, e\le C_K M^{-K/2}$。这里只用所引的鞅恒等式。第一项余量为给 $Y$ 后的相关，用 (3) 第一项及 Pinsker。第二项余量对 $\operatorname{Cov}_{t1}(g,s_i)$ 和 $A_i$ 作 Cauchy，前者按 $u_i$ 加权的平方和沿 $t$ 积分至多为 (3) 第二项的两倍，后者至多为一。故没有对最终的互信息主项作开方。

## 必须出框再返的两根

用 $W_i=1+R/(1\vee\operatorname{dist}(i,D_*))$，$D_*$ 为本地完整折面。因为两道报告、终端盒在半径上两两隔开，按[开盒根矩 (6)](../twoleg/raw.md#给出两张不同位置的报告)，任意固定 $p$ 有
$$
   \|A_i\|_p\lesssim_p M^C a_R W_i^\nu,\qquad
   \|B_j\|_p\lesssim_p M^C a_R W_j^\nu,\qquad
   \|C_{ij}\|_p\lesssim_p M^C g_R(W_iW_j)^\nu,\qquad \nu<3/4 .
$$
在每根用距完整折面及另一端十分之一以内、且半径至多 $cR M^{-2}$ 的格盒。终端噪声的精度不进入盒内。完整折面邻域用两张平面上盖。另由[普通桥比较 (2)](../separated/aperture.md#条件比较中的桥)，
$$
 E|C_{ij}|\le C\mu_{ij}\{\pi\text{ 回避 }Z\}.
$$
触及 $Q_{5R}$ 内漏线的代价由[漏线式 (2)](fan.md#线带的例外)去掉。对 $Q_{\lfloor an/2\rfloor}$ 内的其余漏线同理，它们距两端至少 $R$，片数可依赖当前固定的 $a/r$，消失项不进入主估计。于是剩下的桥从内侧到外侧必须出 $Q_{\lfloor an/2\rfloor}$，否则最近邻路一定先触及完整折面。由[框外回返 (2)](../surplus/return.md#在近端保持两枚同号)，该部分质量至多
$$
                              C g_R b_{\lfloor an\rfloor}/b_R .
$$

具体取 $\beta<1$ 充分近一，在 (4) 每项提出 $E|C_{ij}|$ 的 $\beta$ 次幂，其余按高矩估计。因两根有径向余量，$G(i-j)\lesssim g_R$。贴棱距 $\delta R$ 内的和先用此界，余下同上节次序撤去漏线项。位置权只剩 $(W_iW_j)^{\nu(2-\beta)}$，$\nu(2-\beta)<1$，在 $R^{-6}$ 归一计数下有一致可积的余量。由 $X_R\asymp R^3g_R$ 得
$$
 \mathop{\mathrm{Ls}}\big[I(P_1:P_2\mid Z)
          + E|\operatorname{Cov}(f,g\mid Z)|\big]
   \le C_K M^{-K/2}+C_\beta M^{C'}
          \limsup_n (b_{\lfloor an\rfloor}/b_R)^\beta .
$$
沿给定磁列及同一超滤使用极限。固定场用[固定场的二荷率 (3)](../pairball/charge.md#固定场的二荷率)，格单位改成 $\lfloor an\rfloor$ 实现同一伸缩不动场。一般列用[两阶增长 (1)](../twoleg/design.md#单步的原格输入)的 $1+2\alpha$。先取 $\beta$ 留严格余量，再取 $M=(a/r)^\tau$，$\tau>0$ 充分小，最后使 $K\tau/2>b$。若 $M$ 未达门槛可乘一份固定大常数，$M^{C'}$ 的指数只来自开盒矩及两份精度，独立于 $K$。遂得到 (1) 的两个幂上盖。

## 从固定精度读到全部磁场

在各自开区取有限个紧支光滑磁窗，按零边界质量分箱，读成固定有限字母。对其原格代表，先保留各自白表，精度为 $T/X_R$。在白表中直接作相同的磁窗线性和，即给每张窗附加方差至多 $C/T$ 的高斯误差。确实相应磁系数的平方和乘 $X_R$ 有界，此处允许依赖已定的 $r$ 和窗口。故按分箱所取代表的误判概率上极限随 $T\to\infty$ 趋零，不依赖预读位置。固定有限字母时，条件信息误差可用两份误判的条件熵界，条件协方差的一阶误差用有界性。整个操作只需先任取一个固定 $T$，在两层极限后才把误判送零。

对固定正则内缩片，给 $Z$ 后上述每个字母、联合字母的条件概率由[原角投影的夹逼](../extended/netgerm.md#夹逼)强实现相应磁投影。若在两端都要读 $\mathcal Z$，先允许同一正则内缩片中的有限字母，再穷竭到 $\mathcal Z$。条件概率按嵌套投影收敛，有限概率单纯形上的熵连续有界。故对每个固定的磁分箱和测试得 (1)，用可数增细分箱给条件互信息取上确界，用有界一阶逼近给两个一般测试。此处无需真角无噪端与逐点白报告的总变差比较。
