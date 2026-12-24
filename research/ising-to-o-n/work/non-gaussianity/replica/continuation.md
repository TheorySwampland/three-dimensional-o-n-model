# 跨盒旧桥在首次入带前的任意新端试验

**研究推导，待复核。** 采用[跨盒桥与任意内尺度](collar.md)的记号和[未闭端的一致估计](oblique.md)。三维最近邻零场铁磁单位球面，固定有限整数 $N\ge3$，偶周期磁化率端点 $\beta_*$ 的平移不变选态，先取热力学极限。取 $3/2<\rho<3$，外端 $R$ 与内端 $r$ 是宽二荷纪录，$r\ll L\le R$。**不要求 $L/r$ 至少为 $R$ 的固定正幂，也不要求 $R/L$ 有上界。**

## 结论

令 $\mathbb P$ 为[两枚光滑体积窗间的普通桥概率](collar.md#未闭端)，$w,v$ 在 $x_1<-2R$ 及 $x_1>2R$，$V(w,v)\gtrsim1$。下文 $\tau$ 遍历首次入 $x_1\ge-L$ 以前所有前缀，含该次入步及此前各次停留内部。历史不读真实终点，$q=q_\tau$ 是当前平方半径。取 $D=Q_r$，$m_r=r^3 b_r$，$f=\mathbf1_D/(r^3\sqrt{g_r})$。

对每个固定 $p\ge1$，除去 $\mathbb P$ 概率 $O_p((r/L)^{1/100})$ 的例外，对全部 $\tau$ 及任意非负端窗 $P$ 同时有
$$
       \boxed{\quad
            \int (T_D/m_r)^p\,d\mu^q_{P,f}
                                  \le C_p V_q(P,f).
              \quad}                                                \tag{1}
$$
左侧是**在当前余图新开**的普通桥从 $P$ 到 $f$，$T_D$ 为它在 $D$ 中的实际总时间。不假设 W。若 $r\to\infty$，则在同一概率范围还有
$$
      \boxed{\begin{aligned}
            \int T_D\,d\mu^q_{P,f}&\ge c_0m_r V_q(P,f),\\
            \mu^q_{P,f}\{T_D\ge c_0 m_r\}&\ge c_0 V_q(P,f)
      \end{aligned}}                                                 \tag{2}
$$
对某固定 $c_0>0$。这里 $P$ 可以是看完已读路径以后选定的任意格点，也可以用当时的活动点。若按新终窗续走，真实端点的试验用同一份扣量。没有把原来以 $v$ 为终窗的续接概率等同于以 $f$ 为终窗的续接概率。

分母中完整保留新桥质量，例外按**原跨盒桥概率**计，不含 $g_R^{-1}$ 或到达位置数。若另有密度至多一、总概率为 $\pi$ 的历史筛选，以上例外上界仍须除以 $\pi$。本页没有消去这种再次筛选的费用，也未处理带上此前各层时间势的切口。

## 有未闭端和没有未闭端的同一张余图

以下令 $d$ 取不超过 $r$ 的二进尺度、$r$ 本身及分格中使用的尺度，后者每一档按固定公比递减。记
$$
   \lambda=d/L,\quad \beta_d=B_d/a_d,\quad X=I_x,\quad Y=I_y,
       \qquad I_x=\delta_x/\sqrt{a_d},\quad a_d=X_d/d^3 .
$$
这里 $X,Y$ 为两枚不同的真点窗。除非另注，真点在 $Q_{Cr}$，互距介于 $\delta d$ 和 $C d$，每组只需一至两枚。令 $A,B$ 是[统一估计](oblique.md#一致估计)中的普通腿，可为真腿或近处的光滑体积窗。下文只用固定多种模板及其平移。写
$$
          U=V_q(u,v),\qquad
          \Lambda(W)=\langle z_u W\rangle_q/U,\qquad
          \widetilde C(W)=\Lambda(W\bar z_v).
$$
停止时未闭端为 $u$。在任一固定停止规则上，按[空间一致估计 (1)–(2)](oblique.md#一致估计)及 Markov，除去概率 $O((r/L)^{1/100})$，对全部这些位置和尺度有如下三种上界。

* 中性测试 $\widetilde C(W)$ 与原图 $\langle W\rangle$ 的误差至多 $\lambda^{1/8}$，其中 $W$ 是上引 (2) 的测试。任一上引 (1) 中**不带外窗**的净负一荷表满足 $|\Lambda(W)|\le\lambda^{1/8}$。
* 带外窗的净负一荷表按同一 (1) 的单位有 $|\Lambda(W)|\le\lambda^{-1/50}$。
* $V_q(v,v)\le (L/r)^{1/50}\le\lambda^{-1/50}$。这是[终窗在当前图的矩 (8)](../positive/crossing.md#保留一枚未完端)，只须上界一个固定阶矩，用的是[末图普通二点 (7)](../slow/return.md#当前图的结论)和原图的普通磁矩。

前两种按 $d/L$ 的正幂求和，第三种只用一次。以下每个条件若在某处不成立，均可停止在首次越界时刻，预留阈值的固定比例。先在有限图的步数和停留时间网格上这样做。停留内各读数连续，分母为正处可放开截断，分母为零的前缀不携带桥质量。因此这些条件同时用于所有 $\tau$。

先有
$$
    V_q(A,v)\lesssim \Lambda(\bar z_A |z_v|^2)
                   +V_q(v,v)\Lambda(\bar z_A)\lesssim\lambda^{-1/50}.
                                                                    \tag{3}
$$
这是[换终窗 (9)](../positive/crossing.md#保留一枚未完端)，对真腿同样成立。对 $W=z_A\bar z_B$，四标签三角式给
$$
    |\sqrt{V_q(A,B)}-\sqrt{\widetilde C(W)}|
          \le\sqrt{V_q(A,v)\Lambda(\bar z_B)} .
$$
于是
$$
               |V_q(A,B)-V(A,B)|\lesssim\lambda^{1/25}.             \tag{4}
$$
这里 $A,B$ 若都是真腿，要求两点互异。

记 $H_X^q(A,B)=\langle z_A z_B\bar z_X^2\rangle_q$。由[常数一的根式交换 (1)](../reconnect/exchange.md#结论)
$$
 \begin{aligned}
  \left|\sqrt{H_X^q(A,B)}
                 -\sqrt{\widetilde C(z_A z_B\bar z_X^2)}\right|
       &\le \sqrt{V_q(A,v)\Lambda(z_B\bar z_X^2)}
              +\sqrt{V_q(B,v)\Lambda(z_A\bar z_X^2)} .
 \end{aligned}                                                       \tag{5}
$$
一个方向从 $+u,-v$ 中交换 $+u$，另一方向从全部六腿与空表中交换 $-v$。两次交换都没有拆掉 $-2X$。若 $A,B$ 为光滑内窗或其中一枚是 $Y$，用 (2) 的单二荷测试，混合窗由极化得到，则
$$
         |H_X^q(A,B)-H_X(A,B)|\lesssim\lambda^{1/25}\beta_d .
                                                                    \tag{6}
$$
若把 $A$ 换成外窗 $v$，只要求上界。(5) 右侧的 $V_q(v,v)$、$\Lambda(z_v\bar z_X^2)/\beta_d$、$V_q(B,v)$ 均至多 $C\lambda^{-1/50}$，左侧根号内的第二项除以 $\beta_d$ 也至多 $C\lambda^{-1/50}$。因此
$$
                     H_X^q(v,B)\lesssim\lambda^{-1/25}\beta_d .
                                                                    \tag{7}
$$

## 两枚指定真点

取半径系数 $\kappa\ll\delta$ 的光滑小体积窗 $F_x,F_y$，均按 $d$ 的单位，且 $F_x$ 在 $Q_{\kappa d/2}(x)$ 有正底，$F_y$ 同理。置
$$
                Z=z_X\bar z_{F_x} z_{F_y}\bar z_Y .
$$
对 $d$ 大于所需固定门槛，按[体积辅助偶极的分母](collar.md#用小体积窗替换点偶极)及 (4)，$\langle Z\rangle_q\lesssim1$。同时
$$
                           \widetilde C(Z)\gtrsim1 .
$$
确实在 $+u,-v$ 背景下用四标签式，同中心普通响应各至少 $c\kappa^2$，跨组两项的积至多 $C_\delta\kappa^6+O(\lambda^{1/8})$。先固定充分小的 $\kappa$，再令 $L/r$ 充分大。

在共同背景 $Z$ 上对 $+X,-Y,+u,-v$ 作交换，得
$$
 \begin{aligned}
   \langle Z z_X\bar z_Y\rangle_q\,\widetilde C(Z)
     \lesssim{}&\langle Z\rangle_q\,\widetilde C(Z z_X\bar z_Y)
                         +\langle Z z_X\bar z_v\rangle_q\,
                                              \Lambda(Z\bar z_Y).
 \end{aligned}                                                       \tag{8}
$$
第一项按[含未闭端的二荷对测试 (2)](oblique.md#一致估计)及[原图窗界 (2)](collar.md#不在内尺度要求纪录)至多 $C\beta_d^2$。第二项的后因子不含外窗，故至多 $C\lambda^{1/8}\beta_d$。对前因子按[双荷一起抽取](../summable/group.md#两个正号组)，$X$ 的两个伙伴若都在内侧，用 (6) 和 (3)，若其中一枚为 $v$，用 (7) 和 (4)。因此前因子至多 $C\lambda^{-1/25}\beta_d$。得到
$$
       \boxed{\quad
              \langle z_X^2\bar z_Y^2 z_{F_y}\bar z_{F_x}\rangle_q
                                          \lesssim\beta_d^2 .
             \quad}                                                  \tag{9}
$$
正展开允许将两枚窗缩小为各自支在指向胞内八分体的硬小窗。此处只用上界。

## 用任意内尺度的体积窗交换弱腿

先记 (4) 的一个推论，对任意 $x\in Q_{Cr}$、$d\le r$，
$$
          \sum_{|y-x|_\infty\le d}
                   |V_q(x,y)-V(x,y)|\lesssim (d/L)^{1/25} X_d .     \tag{10}
$$
此处 $x,y$ 恢复原始点单位。分二进壳用 (4)，每壳的 $X_{d'}\le C X_d$，幂次误差可和。同点因未扣量而严格相等。因此 (9) 中缩小后的硬窗在各自中心仍有普通正底。

沿用[宽纪录的分格计算](wide.md#分离标记在余图上的逐腿估计)，新桥的第一端现在为任意格点 $P$，$h_x=V_q(P,x)$。取充分大的奇数 $n$，分格公比 $D_0$ 另取充分大固定。考虑边长约 $d$ 的子胞 $E'\subset D$，内有 $n$ 枚标记 $x_i$，互距及到 $P,t$ 各至少 $l\asymp d/D_0$，其中 $t\in D$。固定 $\sigma_i=\pm1,\ \sum_i\sigma_i=1$，$I=\{i:\sigma_i=1\}$。对所有 $d$ 大于固定门槛，有
$$
 \begin{aligned}
  C_q(2\textstyle\sum_i\sigma_i x_i-P-t)
    \lesssim_{n,D_0} (r/d)^3 B_d^{n-1}
        \left(B_d\sum_{i\in I} h_{x_i}
              +d^{-3}\sum_{i\in I}\sum_{z\in E'}
                                     H^q_{Pz}(x_i)\right) .
 \end{aligned}                                                       \tag{11}
$$
右边 $H^q_{Pz}(x_i)=C_q(2x_i-P-z)$，三处都不带点定标。

为证，先给每个 $x_i$ 及 $t$ 使用 $I$ 的点单位，$P$ 不变。在各 $x_i$ 处取朝胞内的硬小窗 $Y_i$，半径为 $\kappa d/2$，高度为 $1/(d^3\sqrt{a_d})$，系数 $\kappa$ 还可依赖 $n,D_0$。按 (10)，$V_q(I_{x_i},Y_i)\gtrsim\kappa^2$。异组普通配对分别至多 $C_{D_0}$、$C_{D_0}\kappa^3$、$C_{D_0}\kappa^6$，由 (4) 的真点版本逐点求和。按[体积偶极分母的证明](collar.md#用小体积窗替换点偶极)，任一子集和朝向的辅助偶极有固定正下界。所有局部内窗之间的配对，包括同处重合的，均可由 (10) 放大到整个固定倍数盒控制。

其余逐腿递推所需的费用如下。

* 一个指定双荷和两个伙伴时，若伙伴均为内窗，先罩入同一个以双荷为心的光滑内窗，由 (6) 付 $C\beta_d$。若一个是同胞其它中心的真腿，同用 (6)。两个均为其它真腿时，用中间正底体积窗 $G$ 作[三角交换 (3)](../traceaxis/active.md#换端时的两项)，即
  $$
      H_X^q(U_1,U_2)V_q(X,G)
           \lesssim V_q(X,U_1)H_X^q(G,U_2)
                   +V_q(X,U_2)H_X^q(G,U_1).
  $$
  这不要求两个伙伴彼此分离。
* 若伙伴是离该胞更远的 $t$，取与其距离可比的较大二进尺度 $d'\le r$，距离超过 $r$ 时取 $r$。普通二点由 $a_{d'}\lesssim a_d$ 控制。在 $H_X^q(G,I_t)$ 中，把 $G$ 罩入 $d'$ 的大窗，费用至多 $C(d'/d)^3\sqrt{a_{d'}/a_d}$。其余 $I_t$ 和双荷从 $d'$ 换回 $d$ 后，由 (6) 及 $B_{d'}\le B_d$ 得上界 $C(r/d)^3\beta_d$。这里 $b_l$ 沿轴不增。**只有一枚** $t$，每次交换它只在一张表，故 $(r/d)^3$ 在任何分支只付一次。
* 一对双荷各有辅助窗时正是 (9)。按同一[逐腿权递推](../../large-charge/tensorhardy.md#从标签交换到逐腿权)，有无辅助腿均给每个双荷付 $\beta_d$，不需要孤腿改进。

用 $\sum_{i\in I}(I_{x_i}-Y_i)$ 作第二表，冻结每处一枚共同正腿，从 $-P$ 交换。若换入 $-Y_i$，无 $P$ 表付 $C(r/d)^3\beta_d^n$，有 $P$ 表按普通抽取付 $C\sum_{i\in I} h_{x_i}/\sqrt{a_d}$。若随同一枚 $+I_{x_i}$ 转移，无 $P$ 表付 $C(r/d)^3\beta_d^{n-1}$，另一表只剩一枚双荷，付
$$
            C\sum_{j\in I}\left(\beta_d h_{x_j}/\sqrt{a_d}
                                        +H^q_{I_{x_i}}(P,Y_j)\right).
$$
末项至多 $C(d^3 a_d^{3/2})^{-1}\sum_{z\in E'}H^q_{Pz}(x_i)$。除去第二表分母，再乘 $a_d^{n+1/2}$ 还原原始点单位，得到 (11)。

## 归一试验

对 $D$ 内终点和新桥总质量记 $a=\sum_{t\in D}h_t$，一访记 $u_1=\sum_{t\in D}\int T_D\,d\mu^q_{P,t}$。各层 $U_j$ 如[不在底层除以局部桥质量](wide.md#不在底层除以局部桥质量)。令 $d\asymp r D_0^{-j}$，到固定大小停止。用 (11) 代替该页 (3)，其余相同，得到
$$
       U_j\le C_n U_{j+1}
         + C_{n,D_0}(d/r)^{(n-1)(3-\rho)-6}
                  (m_r^n a +m_r^{n-1}u_1).
$$
这里用 $d^3 B_d\lesssim(d/r)^{3-\rho}m_r$。先取奇数 $n\ge p$，$(n-1)(3-\rho)>7$，再取 $D_0>C_n+1$，再定内窗系数 $\kappa$ 及最小试验尺度。各温度和几何参数固定后只需 $L/r$ 足够大。底层时间不超过胞体积，迭代价至多 $C r^4 a\lesssim m_r^n a$。由 $u_1\le U_0^{1/n}a^{1-1/n}$ 吸收，得 $U_0\lesssim m_r^n a$。插值并对 $P$ 作非负线性组合即得 (1)。

最后，对 $x\in D$ 选指向盒内的八分体 $x+[0,r]^3$ 的坐标变号像。用[八分体的一访 (8)](../positive/landing.md#八分体的一访)的四盒安排，取支在该八分体的光滑窗 $F_x\le f$，有 $H_x(F_x,F_x)\gtrsim b_r$。确实该节只在 $r/2$ 用[宽纪录处的四盒差与原桥高矩](../twoplane/regular.md#只用带标签交换取得四盒差)，两普通端相对于指定中心的每个坐标都离八分体边缘至少固定比例 $r$，故可在内缩的八分体有正底，且模板只有八种。此处无需该文用于其它步骤的可积纪录或 W。由 (6) 得 $H_x^q(f,f)\gtrsim b_r$，由 (10) 得 $V_q(x,f)\lesssim\sqrt{g_r}$。代入[任意活动端的一访下界 (8)](../positive/front.md#对任一活动端的同一张余图)，对 $x\in D$ 求和，得到 (2) 第一式。第二式由 (1) 的二阶和 Cauchy 得到。
