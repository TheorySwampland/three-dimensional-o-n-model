# 同一条桥在两根轴接入的块有无穷交量

**研究推导，待复核。** 取三维最近邻铁磁球面、偶周期磁化率端点 $\beta_*$、W 及纯牛顿可积纪录。在[两轴的接入实验](locality.md)中，给定一条普通桥，分别试验把它放回 $X$ 轴或 $Y$ 轴，保留两次试验中接入的底块。两批块的真实同点交量以固定正概率超过任意常数。这里用的是两次试验共用同一条桥，不要求能把一条路同时物理地放回两次。

## 结论

先取 $N=3$。固定非负光滑非零紧支窗 $f,u$，$G(f,f)=1$。取一条 $f,f$ 普通桥 $\gamma$，按质量归一。在余图 $X,Y$ 轴分别给出 [FK 底表及接入标记](raise.md#单轴比较)，以 $I^a(v)$ 表相应底块的所见编号集，桥的编号为一。实色 $X_v,Y_v$ 已含 $\sqrt2$ 和余图半径。记

$$
      J_R(u)=\frac1{\alpha m_R}\sum_v u(v/R)|X_vY_v|
          \mathbf1_{\{1\in I^X(v),\ 1\in I^Y(v)\}},\qquad
                   \alpha=1/\sqrt2,\quad m_R=R^3 b_R .
$$
则先取偶周期热力学极限、再送格距时，有
$$
           \boxed{\qquad
            \inf_{A<\infty}\liminf_R
                            \Pr\{J_R(u)> A\}>0 .
                  \qquad}                                          \tag{1}
$$
不含把桥放回时绝对值的直接增加。在连续极限中，每保留一层分离的小尺度都能给出固定的一次下界和二次上界。这里不把这些尺度选到与格距同时变化。

取两张底表和轨迹的任意共同极限，磁块测度分别记为 $c,d$。按[真实交量](../reconnect/sign.md#两轴的独立符号)取
$$
       \Gamma_{cd}(h)=\lim_{l\downarrow0}
                        \int h(z)c_l(z)d_l(z)\,dz
$$
为非负测度，$c_l,d_l$ 用光滑近似单位平滑。这是 $J_R(h)$ 中相应块对的同点系数在不加标记限制时的极限。按[余图的混色标记](../skew/local.md)，对全部块对的平方和取平均时仍有平滑逼近，且无小块尾部。由[接入判别 (4)](locality.md#三分量时的反向结论)，只须证明

$$
        \Pr\left\{\sum_{c,d}\Gamma_{cd}(u)
              \mathbf1_{\{\gamma\cap\operatorname{supp}c\ne\varnothing,\
                           \gamma\cap\operatorname{supp}d\ne\varnothing\}}
                          =\infty\right\}\ge c_*>0 .                \tag{2}
$$
确实可先只保留任意有限编号并对正项取下极限。常数将在共同子列间一致。

## 单轴容量的上尾

写
$$
              p_c=1-G^{\operatorname{supp}c}(f,f).
$$
它等于另一条独立 $f,f$ 参考桥碰到该块支撑的概率。取非负光滑非零母窗 $a$，支在单位开球，$a_{z,r}(x)=r^{-5/2}a((x-z)/r)$，以下缩写为 $a_r$。对 $0<r\le1$、任意 $z$、$M\ge1$，
$$
       \boxed{\quad
        \mathbb E\sum_{c:p_c\ge Mr} c(a_r)^2
                                   \le C M^{-1/3}.
              \quad}                                                \tag{3}
$$
对 $d$ 同样。

设底表场 $X=\sum_c\sigma_c c$，按 $e^{tX(f)-t^2/2}$ 倾斜，$t=(Mr)^{-1/2}$。给每个正号块独立作概率 $1-e^{-2tc(f)}$ 的外点接入，负号块不动。令 $A$ 为接入块的磁测度之和。给定各块和外点接入表，未接入块的号仍独立公平。确实平均掉号后各块接入概率为 $\tanh(t c(f))$，而接入和局部有限，由 $\sum c(f)c(h)$ 有限和倾斜的绝对连续性即可。

按[给定一枚块以后的场 (7)](locality.md#给定有限个磁块后的场)，对任意非负测试，未接入块在倾斜以后的强度等于原强度乘 $e^{-tc(f)-t^2p_c/2}$。因此
$$
 \begin{aligned}
    \mathbb E\sum_c c(a_r)^2(1-e^{-t^2p_c/2})
       &\le G(a_r,a_r)
                   -\mathbb E_t\sum_{c\ {\rm 未接入}}c(a_r)^2\\
       &=\operatorname{Var}_t A(a_r).
 \end{aligned}
$$
最后用总方差，因 $X(a_r)$ 在倾斜后仍有原高斯方差。$A(a_r)$ 是它的条件均值，故四阶矩有一致界，且 $0\le\mathbb E_t A(a_r)=tG(f,a_r)\le C/\sqrt M$。一次、四次矩之间插值即得 (3)。

## 在小球中选取两枚块

取紧盒 $K$，其固定邻域上 $u$ 有正下界。$z\in K$，令 $h_r(x)=r^{-2}h((x-z)/r)$，$h$ 也是非负光滑非零单位球窗。给定 $\gamma$ 后有
$$
 \begin{aligned}
   \mathbb E\!\left[\sum_{c,d}\Gamma_{cd}(h_r)c(a_r)d(a_r)
                                        \ \middle|\ \gamma\right]
        &=\int h_r(Ga_r)^2=C_0>0,\\
   \mathbb E\!\left[
        \left(\sum_{c,d}\Gamma_{cd}(h_r)^2\right)^j
                                        \ \middle|\ \gamma\right]
        &\le C_j\qquad(j=1,2,\dots).
 \end{aligned}                                                       \tag{4}
$$
确实给定全部底表及轨迹后可独立抽两批公平号。平滑交量是平滑磁积的符号系数。去平滑用余图投影，两根磁场在给定轨迹时仍为独立牛顿场，见[路径筛选](../reconnect/spare.md#余图中的二次投影)及[零场普通桥](../saturation/zero.md#牛顿平台)。第一式还原两个磁端及一份混色乘积。第二式用条件 Jensen 上控为该混色乘积的 $2j$ 次矩，按牛顿缩放与 $z,r$ 无关。只读单轴时，**整张**非零磁块测度表都与 $\gamma$ 独立。本证明没有要求两张表一起独立于 $\gamma$。

称 $c$ 在此球合格，若
$$
         l_0\le c(a_r)\le l_1,\qquad
         \iint G(x-y)a_r(x)a_r(y)c(dx)c(dy)\le L/r,
                    \qquad p_c\le Mr .
$$
其中 $l_0>0$ 充分小，$l_1,L,M$ 充分大。可以使
$$
      \mathbb E\sum_{c\ {\rm 不合格}} c(a_r)^2
$$
一致任意小。上质量尾用 $\sum c(a_r)^2$ 的各固定阶矩，能量尾用
$$
      \mathbb E\sum_c\iint G(x-y)a_r(x)a_r(y)c(dx)c(dy)
                    =\iint G(x-y)^2 a_r(x)a_r(y)\,dx\,dy=C/r
$$
及 $c(a_r)\le l_1$。容量上尾用 (3)。小质量尾可直接用[全图小块平方和](../positive/tiny.md#局部小块的质量)的同块估计。

具体地，以半径 $\epsilon r$ 平滑 $a_r c$，在其支撑的稍大球内对两中心取 Cauchy。小块平方和的平方至多
$$
       C r^6\sum_{c,c'\ {\rm 小}}
           \left(\int (a_r c)_{\epsilon r}
                         (a_r c')_{\epsilon r}\right)^2 .
$$
对角均值至多 $C\epsilon^{-6}l_0^2$。异块内积由高度 $Cr^{-5}$ 乘两块的平滑交量上控，其平方和在取均值以后用平滑磁平方的条件方差控制。$r^{-2}$ 高度的放大球平滑包络下此方差至多 $C\epsilon$，由同色分离证明中高斯 Wick 平方的缩放误差给出。这里整体因子恰为 $r^6 r^{-10}r^4=1$。先缩 $\epsilon$ 再缩 $l_0$ 即可。此论证也适用于有相同输入的余图极限。

对 $d$ 作同一选择。对任意按两轴各自选择的块类 $\mathcal C,\mathcal D$，令
$$
           Z(\mathcal C,\mathcal D)
             =\sum_{c\in\mathcal C,\,d\in\mathcal D}
                               \Gamma_{cd}(h_r)c(a_r)d(a_r).
$$
其条件二阶矩有一致界，因为
$$
           Z\le \left(\sum_{c,d}\Gamma_{cd}(h_r)^2\right)^{1/2}
                  \left(\sum_{c\in\mathcal C}c(a_r)^2\right)^{1/2}
                  \left(\sum_{d\in\mathcal D}d(a_r)^2\right)^{1/2}
$$
且三因子各有全部条件固定阶矩界。特别对两轴都只取合格块的 $Z_0$，可保证 $\mathbb E[Z_0\mid\gamma]\ge C_0/2$。

## 使同一条轨迹碰到两边

对合格 $c$，概率测度 $\sigma=a_r c/c(a_r)$ 的牛顿能量至多 $C/r$。因此从距 $z$ 至多 $2r$ 的任意位置开始，普通布朗运动在离开 $B(z,8r)$ 以前碰到
$$
                       E_c=\overline{B(z,r)}\cap\operatorname{supp}c
$$
的概率至少为固定 $\kappa>0$。确实将 $\sigma$ 限在 $G\sigma\le 2C/r$ 的紧集，质量至少一半，限制后的势在全空间至多 $4C/r$，用离支撑最近的点比较即可。在起点其势至少为剩余质量除以 $3r$，退出时至多该质量除以 $7r$。在接近支撑或退出时停止调和势，再缩小邻域即可得到该下界。于是
$$
                         p_c\ge\kappa_0 r                            \tag{5}
$$
对某个固定 $\kappa_0>0$ 成立。事实上参考桥以 $f(x)dx$ 为起点权，碰到集合以后可用终点势 $Gf$ 在固定紧区的正下界；从起点先碰到 $B(z,2r)$ 的积分概率与 $r$ 可比。

固定整数 $k$。在参考桥上令 $E$ 为先碰到闭球 $\overline{B(z,2r)}$，此后走到半径 $8r$ 再回到半径 $2r$，共完成 $k$ 次往返。对固定 $k$，
$$
      \Pr(E)\asymp_k r,\qquad
      \Pr\{\gamma\cap E_c=\varnothing\mid E\}
                       \le C(1-\kappa)^k
$$
对每个**确定**的合格块成立，第二式的 $C$ 与 $k$ 无关。
这是因为每次从外球回到内球的概率固定为 $1/4$，末次回到内球后积分余下终点权，$G f$ 有统一上下界。每次由内球到外球仍可用前述碰撞下界。

给定 $E$ 后，无条件的单轴块律不变，且对任一轴，
$$
       \mathbb E\left[
          \sum_{\substack{c\ {\rm 合格}\\
                          \gamma\cap E_c=\varnothing}}c(a_r)^2
                                    \ \middle|\ E\right]
           \le C(1-\kappa)^k .
$$
这只用了每张单轴表各自与 $\gamma$ 独立。以 $Z_*$ 表在 $Z_0$ 中还要求 $\gamma\cap E_c$ 与 $\gamma\cap E_d$ 均非空。沿用上节三因子界，对被删轴用二阶，另两因子用四阶。取 $k$ 充分大便有
$$
         \mathbb E[Z_*\mid E]\ge C_0/4,\qquad
                    \mathbb E[Z_*^2\mid\gamma]\le C .
                                                                    \tag{6}
$$

## 各球和各层的求和

在 $K$ 中取间距 $4r$ 的网格 $\mathcal N_r$，令
$$
           W_r=r^2\sum_{z\in\mathcal N_r}
                       \mathbf1_{E(z,r)} Z_*(z,r).
$$
则 $\mathbb E W_r\ge c>0$，$\mathbb E W_r^2\le C$。前者由 (6) 直接相加。后者先对 $\gamma$ 条件取 Cauchy，再用
$$
           \Pr(E(z,r)\cap E(z',r))
                      \le C r^2/(r+|z-z'|).
$$
这只须按两球的首次相遇次序使用球命中概率及终点势上界。双和乘 $r^4$ 后有界。

由 (5)，只有 $p_c,p_d\in[\kappa_0 r,Mr]$ 才计入 $W_r$。选充分分离的几何半径 $r_j$，使这些区间互不相交。由于 $a_r$ 的块质量有上限、$r^2h_r$ 有界、每层各球支撑不交，且 $u$ 在所用位置有正下界，
$$
       \sum_{j=1}^m W_{r_j}\le
          C\sum_{c,d}\Gamma_{cd}(u)
              \mathbf1_{\{\gamma\cap\operatorname{supp}c\ne\varnothing,\
                           \gamma\cap\operatorname{supp}d\ne\varnothing\}} .
$$
左侧一次矩至少 $cm$，二阶矩至多 $Cm^2$。用二阶矩下界并令 $m\to\infty$ 就得到 (2)。层与层不需要独立。

这一步不能对真正不交的分色使用。若换成两条独立布朗轨迹，两根轴各自要求一条轨迹碰到所用球，概率只有 $O(r^2)$，本证明中每层的固定下界随即消失。

## 任意分量的余图版本

取任意固定有限 $N\ge3$，仍有一条指定的 $f,f$ 普通桥，另在同图上指定 $n$ 条 $b_j,b_j$ 桥，均取指定配对，归一到概率。这里 $b_j$ 为光滑非负紧支磁窗，$G(b_j,b_j)=1$，$\{b_j>0\}$ 递增穷竭全空间，且 $f/b_j$ 一致有界并可光滑延拓。例如取 $f$ 加上一枚方差一且在充分大盒内严格正的窗，再作共同归一。$J_R$ 只读第一条桥的接入标记，余图在全部 $n+1$ 条桥扣完以后取。则
$$
          \boxed{\qquad
            \inf_{A<\infty}\liminf_j\liminf_n\liminf_R
                   \Pr\{J_R(u)>A\}>0 .
                  \qquad}                                          \tag{7}
$$
每层均先取其内层极限，不要求互相一致。这里不将额外 $n$ 条桥全部去掉。

为证，对 $n+1$ 条 $b_j,b_j$ 桥的实验，在其间独立等概选择一枚编号，以两端各乘 $f/b_j$ 改权，就是所用的第一条桥。该权的一致上界保证可在全空间的取限中仍只看 $f$ 窗的端点和轨迹。对以下各步，均可按固定数目的磁块、正质量门槛和可数窗取共同子列。

* 不读接入标记时，第一条参考桥甚至与两轴底表**联合**独立，表的边缘不因端点换窗而改变。固定 $j$，对有界连续路径测试，将该权乘路径测试对全部编号平均。格距极限后独立参考桥保证算术平均的二阶误差为 $O_j(n^{-1/2})$。因此即使表与其余路径有关，仍可把所选路径替换成独立参考桥。这也可直接用[匿名探针 (6)](../arrival/blind.md#新增数目较少的桥不改变所给资料的律)。混色量 (4) 和条件高矩只需[余图的混色逼近](../skew/local.md#混色标记的位置律)。
* 在任一轴把指定的非零块以门槛标出，在 $n$ 和 $j$ 的共同极限中，该块外的条件高斯核就是在其支撑杀死的核。这里用[确定桥数的未接入核](../arrival/censor.md)、[余图的零值等价 (2)](rooted.md#取样与结论)和[支撑外的下界 (2)](../skew/exterior.md#结论)。所以 (3) 仍然成立。
* 同一结论还给出未接入一枚所选块的**经验测度**对端点和占用的边缘。转到 $f$ 窗，就是参考桥限制到避开该块支撑的部分。确实在取全空间极限以前先以 $b_j(x)b_j(y)$ 除去端点权，然后在两个端点的固定紧区上乘回 $f(x)f(y)$，这是所引全空间核的取法。经验总测度的同一边缘则为完整参考桥。由于连续路径的占用支撑就是轨迹范围，在这两份测度和块的联合资料上即可识别是否碰到支撑。因而第一条桥满足[支撑判别 (4)](locality.md#三分量时的反向结论)的同一等价式。

上述判别在各轴分别成立，对两轴的可数批次取交即可。这里没有按闭支撑的相交事件直接作弱极限。其余证明从 (3) 到 (6) 不变，因而得到 (7)。
