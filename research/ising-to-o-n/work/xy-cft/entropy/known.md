# 给定全部真内角的多份替换

三维自由 XY 在 $\beta_\chi$。记 $X_L=\sum_{x\in Q_L}\mathbb E s_0\cdot s_x$，$u_L=X_L/L^3$。只取
$$
            u_l\le C (L/l)^p u_L\quad (1\le l\le L),
                          \qquad 1<p<3/2 .
$$
这包括[严格增长纪录](residual.md)及[非零全格距极限](../normalization.md)下的全部尺度。不设标准柱曲率上界。

令 $A$ 是坐标长方体内的全部真自旋，或一整个坐标半空间的全部真自旋，亦可取仅从这些变量产生的任意记录。点表 $I$ 在边长 $CL$ 的盒内，各点到上述区域的最大范数距离至少 $L^{1-\sigma}$。比较[有界标记与磁报告](sensor.md)，或比较[稀疏原角与磁报告](raw.md)，所有报告位置取 $I$。设 $D_{P\mid A}$ 是给定 $A$ 时报告对纯参考的相对熵，$Q_{k,P\mid A}$ 是给定 $A$ 后再按真实报告平均的 $k$ 份后验律。$G$ 记相应的高斯实验。对有界标记保留整份原格样本，对稀疏原角仅保留 $I$ 外全部原角。

固定 $k\ge2$。存在 $\sigma,\eta,\delta>0$，使 $0\le t\le L^\eta$ 时
$$
 \boxed{\quad
   \mathbb E_A\left[|D_{P\mid A}-D_{G\mid A}|+
      \|Q_{k,P\mid A}-Q_{k,G\mid A}\|_{\rm TV}\right]\le C_k L^{-\delta}.
       \quad}                                                       \tag{1}
$$
特别地 $|I(A:P)-I(A:G)|\le C L^{-\delta}$。无需先验地假设 $A$ 同全体读取区之间的真角互信息有界。以下同样控制多份后验中的联合高次预测。

## 共用真记录的多份原样本

令 $\Lambda_j$ 为先读 $A$ 再取 $j$ 份条件独立的原格样本所得的律。更一般地，允许这些样本划分成若干组，各组以独立的真记录照此产生。取[多荷余项](residual.md)的任意有界单点函数 $f_i$ 及其乘积 Haar 投影 $f_i^0$，仅保留常数、单份一次及异份一次乘一次。存在 $\epsilon>0$，对所有充分小的 $\sigma$ 一致有
$$
       \left\|X_L^{-1}\sum_{i\in I}(f_i-f_i^0)\right\|_{L^n(\Lambda_j)}
                          \le C_j L^{-\epsilon} n^{1-\epsilon}
                         \qquad(n\ge1).                             \tag{2}
$$
这里各 $f_i$ 是确定函数。特别地这些函数不能直接随 $A$ 改变。

把 $I$ 拆成至多六部分，各自在某坐标面的前侧，$A$ 来自该面或其后侧，前侧位置离该面至少 $cL^{1-\sigma}$。对固定一部及一条多副本谐波，先只取偶数阶 $n$，展开和的模矩，每个槽有一个位置 $x_i$ 和符号 $\tau_i=\pm1$。只剩一份非零荷时，边缘仍为原场，直接用[双腿抽取 (5)](residual.md#一枚真二荷必须同时抽出两条路)。

有两份或更多非零荷时，第 $l$ 份在其真记录上的因子是
$$
           c_l(A)=\mathbb E\left[\prod_i z_{x_i}^{\tau_i m_l}
                                                 \,\middle|\,A\right],
                   \qquad z_x=e^{\mathrm i\theta_x}.
$$
选两份用 Cauchy。对任一份，由[真过去的反射估计](../pressure/mirror.md#条件似然)及条件 Jensen，
$$
 \begin{aligned}
  \mathbb E |c_l(A)|^2
  &\le \mathbb E\prod_i
               z_{x_i}^{\tau_i m_l}z_{\vartheta x_i}^{-\tau_i m_l}\\
  &\le\prod_i
        \min\{1,C M[R_i(p)+u_L L^{p\sigma}]\}^{|m_l|},
                         \qquad M=\max_l |m_l| .
 \end{aligned}                                                      \tag{3}
$$
其中 $\vartheta$ 为相应格层反射，$R_i(p)=u_L\sum_{r\ne i}(L/(1+|x_i-x_r|_\infty))^p$。第一式可先在镜面对称的自由盒给出整个过去，用给定中间层后两边独立同分布，再由平方预测的对偶上确界传到无限体积和任意记录。第二式按[镜像位置的逐行抽腿](../risk/mirror.md#指定一对频率)，不同槽的镜像距离不小于原距离，同槽的镜像只收一项。二点界对超过 $L$ 的距离亦可用 $Cu_L$，用[轴向比较](../../infrared/scale.md)。

若有某个 $|m_l|\ge2$，让它进入所选两份。其余未用因子只取模界一。由 (3) 两份共付每行至少 $3/2$ 次幂。取 $1<\gamma<\min(3/2,3/(2p))$，用[行和矩](residual.md#三份以上的单腿)，在独立均匀放置于整盒的位置平均下，
$$
       \mathbb E_{\rm pos}\prod_{i\in J}R_i(p)^\gamma
                      \le C^n (n u_L)^{\gamma |J|}
                  \qquad(J\subset\{1,\ldots,n\}).
$$
确实[早邻居计数](order.md#早邻居的数目)只须在 $J$ 中要求早邻居事件，其余槽成功权置零。故降幂至 $\gamma$，展开附加项，若 $F$ 是未归一的谐波和，则
$$
                   \|F/L^3\|_n\le
                          C M^\gamma [u_L(n+L^{p\sigma})]^\gamma .
                                                                    \tag{4}
$$
取充分小的 $d>0$，$n\le L^{-d}/u_L$ 时，除以 $n u_L$ 后节省幂次，只须 $p\sigma\gamma<d(\gamma-1)$。

对其余阶数按[高阶求和](residual.md#三份以上的单腿)，在小盒半径 $L^{1/4}$ 上应用弱一臂 $W_s\le C s^{-b_0}$，$b_0>0$。各放大的小盒与记录支撑相隔，给定各份的共同外部及记录后仍是独立的局部 Gibbs 分布，故同样得到
$$
                       \|F/L^3\|_n\le C L^{-b_0/4}
                                           + C\sqrt n\, L^{-9/8}.
$$
在 $L^{-d}/u_L\le n\le L^d/u_L$ 中取 $d$ 充分小，右边至多 $C L^{-2d}$，更高阶直接用确定界。

剩下的情形至少有三份单腿。保留第三份的均匀预测界
$$
      |c_3(A)|\le C^n\prod_i D_i^{-b},\qquad
      D_i=\min\left(L^{1-\sigma}, \min_{r\ne i}(1+|x_i-x_r|_\infty)\right),
                                                                    \tag{5}
$$
其中 $0<b\le b_0$ 可任意减小。确实可在各位置取半径 $\lfloor D_i/10\rfloor$ 的不相邻小盒，给定共同外部后使用单点一臂。太近或重复的位置只取模界一，它们也都在所用小盒之外。

对前两份仍用 (3)，共收每行一次幂。在位置平均中对它们取 $\gamma$ 次幂，(5) 取共轭指数 $\gamma'$ 次幂。选 $b\gamma'<3/2$。按[早邻居计数 (5)](order.md#早邻居的数目)，只取占数要求一及二进半径，
$$
   \left(\mathbb E_{\rm pos}\prod_i D_i^{-b\gamma'}\right)^{1/(n\gamma')}
                \le C \left[L^{-b(1-\sigma)}+
                                            (n^{1/3}/L)^b\right].
$$
具体地每槽付截断值 $L^{-b\gamma'(1-\sigma)}$ 或半径和
$\sum_r r^{-b\gamma'}\min(1,C n r^3/L^3)^\tau$，取 $b\gamma'/3<\tau<1/2$，在 $L/n^{1/3}$ 两侧求和。于是 $n\le L^2$ 时
$$
                 \|F/X_L\|_n\le C(n+L^{p\sigma}) L^{-b/3} .
$$
把 $\sigma$ 再缩小即可。$n>L^2$ 时用 $L^3/X_L\le C L^p$。

以上对单条所需谐波均得 $C(1+M)^2 n L^{-d'}$，某 $d'>0$。余下[奇偶投影和 Fourier 求和](residual.md#全部频率和可测函数)逐字适用。给定每一份的互补类、读取区外及真记录后，读取区内本类各点仍独立，场强至多 $6\beta_\chi$。独立中心化误差收 $C\sqrt n L^{p-3/2}$，条件均值再用阶乘衰减与单谐波估计插值，得 (2)。

## 初始高斯费用

在固定物理距离和全格距假设下，[加带估计](../risk/dose.md)已给出一般报告的条件相对熵。此处只需高斯，记录允许更近。在上述纪录尺度上，
$$
         \mathbb E_A D_{G\mid A}(t)
                \le C t[(1+t)^p+L^{p\sigma}],
                          \qquad 0\le t\le L^{1/4}.                 \tag{6}
$$
取物理宽度 $\ell=c/(1+t+L^\sigma)$。用[六方向依次加带](../pressure/box.md#一按六个方向向外加带)。初始长方体在真内区每侧多留 $L^{-\sigma}/2$，保证其中无观测点。若有一整张坐标面已分开两区且间距至少 $L^{-\sigma}$，可直接按半空间处理。其余情形只移动须扩大到包含 $I$ 的面，每面移动长度至多常数，末端可向外多走 $\ell$ 以便均匀分档。若为半空间只沿一个方向移动。各方向的初始和中途切点都有长度与 $\ell$ 同阶的活动区，初始切点活动后仍留在内区外，且初始长方体不含观测点。

按[随机空档](posterior.md#只用有界盒的二点幂估计)在每个活动区放互不相交、宽度 $c'\ell j^{-2}$ 的候选带，$j\le m\asymp\sqrt{\ell L}$，每个空档至少八层。每次擦空或加倍作用在贯穿整个读取区的坐标带，按三轴分别作，以前的擦除保留，同一点至多加倍三次。条件相对熵仍沿各组非负精度方向凸。取首个成功空档中点格层作切面，全失败时仍有一层格距。以 $b$ 记切面对下一带报告点的物理间距，$\mathbb E b^{1-p}\le C\ell^{1-p}$。此前报告和 $A$ 都是该面的真过去的后处理。由[单带平方积分 (6)](posterior.md)及条件 Jensen，每带付 $C t b^{1-p}$ 和二阶项，后者在所有带上共付 $Ct^2$。这里把 $c$ 取得充分小以容纳八倍精度。共 $O(1/\ell)$ 步，得 (6)。

## 后验替换

在标记份额 $v$、高斯份额 $1-v$ 的混合实验中，记 $\overline D_v(t)=\mathbb E_A D_{v\mid A}(t)$。由[后验相对熵 (1)](posterior.md)，
$$
 D\big(\mathcal L(A) Q_{j,v\mid A}\,\big\|\,
          \mathcal L(A)\mathcal L(\text{原格}\mid A)^{\otimes j}\big)
                                     \le C_j\overline D_v(2t).
$$
右侧不含真内角对读取区的先验信息。对 (2) 用熵变分，后验 $j$ 抽样下余项绝对均值至多 $C L^{-\epsilon}(1+\overline D_v(2t))$。因此[标记比较的求导](sensor.md#先比较相对熵)原样给出
$$
 \mathbb E_A\left[|\partial_vD_{v\mid A}(t)|+
                    \|\partial_v Q_{k,v\mid A}(t)\|_{\rm TV}\right]
       \le C_k t L^{-\epsilon}(1+\overline D_v(2t)).
$$
确实测试可以依赖 $A$，在所有位置完成有号相加后才取测试的模，所以余项本身不依赖 $A$。连续真角先用[单点条件密度刷新](raw.md#先在未改动的先验上读取条件密度)，仍由 (2) 和奇偶投影估计同一批核。积分后以 (6) 启动[有限次倍增](sensor.md#先比较相对熵)，得
$$
                   \overline D_v(t)\le C t[(1+t)^p+L^{p\sigma}]
                              \qquad(0\le t\le 2L^\eta).
$$
缩小 $\sigma,\eta$ 使 $p\sigma+(2+p)\eta<\epsilon/2$，即得 (1)。从刷新回到原角，按计数表取只读一次且无已读邻点的位置。它们的局部抽样不改变 $A$ 和 $I$ 外自旋，其余位置按[原角恢复](raw.md#在全外部同时恢复真实读取)付 $C t^2 L^{2p-3}$。互信息结论再用无 $A$ 的比较相减。

## 联合预测

固定 $A$ 与当前混合报告后以横线表示后验均值。在有界标记、高斯或刷新实验中，$T$ 可为任一模至多一的复值联合测试，允许依赖真记录、当前报告和一份原格样本。取确定的 $|h_i|\le1$，Haar 常数项和两条一次谐波全为零。则对某 $\delta>0$，
$$
     X_L^{-1}\sum_{i\in I}\mathbb E
       \left[|\overline{T h_i(\theta_i)}|^2+
                                  |\overline{T s_i}|^4\right]
                            \le C L^{-\delta} .                    \tag{7}
$$
取两份或四份后验样本展开平方或四次方。测试及其共轭的乘积在空间和外，先取模再积分，正好用 (2) 和后验相对熵。$T$ 必须对全部位置相同。这里的条件记录含全部真内角，未以有限个磁窗代替。对任意给定 $A$ 的单次实现不主张一致估计。
