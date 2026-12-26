# 一整层上任意局部非线性磁报告的投影

**原格推导，待复核。** 三维零场自由 XY，取 $\beta_\chi$。固定[非零全格距磁极限 W](../normalization.md)，先设[标准柱曲率 H](../../os/vector/twist.md)一致有界。下文的固定秩版本只须 W。目的是在 [Ising 单带切分](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/ExternalField/BandHit.lean)的位置估计两端的后验配对。取得的是通过**整层局部函数之和**的部分。

## 共同输入

以 $\chi_r=\sum_{|x|_\infty\le r}E(s_0\cdot s_x)$，$R=Nr$。在直径 $O(R)$ 的壳中选 $m\asymp N$ 张分隔面，每张取厚度 $O(r)$ 的带 $L_j$，各带重叠次数有界。可用完整立方壳的等间距中层。终端 $T=(A,B)$ 是距观测壳至少 $cR$ 的内外两端全部真角或其私有读数。给定公共精度因子 $\theta$，在整个观测壳逐格读
$$
            X_i=s_i/\sqrt{\chi_r},\qquad
            Y_i=\sqrt\theta X_i+\xi_i ,
$$
噪声为独立标准二维高斯。$\theta$ 均匀取自 $[1,2]$，以下把它并入 $Y$。对每个带再备一张独立噪声下的表
$$
                Z_i=\sqrt u X_i+\eta_i,\qquad i\in L_j,\quad u\ge1.
$$
同一带上的所有函数共用这一份 $Z$。在 $Y$ 后的二阶空间中，令 $\mathcal V_j$ 为所有支撑直径至多 $Cr$ 的 $Z$ 局部函数的闭线性张成，含常数。允许看过 $Y$ 后再选整张函数表。记 $\Pi_{j,T}$ 为到 $\mathcal V_j$ 的正交投影限制到中心化的终端空间。对每个 $\epsilon>0$ 有 $C_\epsilon,B_\epsilon<\infty$，使
$$
  \boxed{\qquad
     \frac1m\sum_j E\|\Pi_{j,T}\|_{\rm HS}^2
             \le C_\epsilon e^{C_\epsilon u^{B_\epsilon}} N^{-1+\epsilon}.
     \qquad}                                                        \tag{1}
$$
特别对给定 $Y$ 后各自中心化、二阶范数至多一的任意 $F(A),G(B)$，经 $\mathcal V_j$ 的配对
$$
            |\langle\Pi_{j,T}F,\Pi_{j,T}G\rangle_Y|
                          \le \|\Pi_{j,T}\|_{\rm HS}^2               \tag{2}
$$
也有 (1) 的上界。两端函数可随这张面选择。精度 $u$ 可增长到足够小的对数幂。有限自由子图同样可用全格的磁单位和常数。

## 贴住片边的其它报告

任取直径至多 $C_0r$ 的格片 $D$。允许另有距 $D$ 至少 $c_0r$ 的真实资料 $T_0$，还给定任意子表的基础报告 $Y'$，包括可贴住 $D$ 的完整余表。以 $f_v$ 表在给定 $(T_0,Y')$ 后，用新噪声读 $D$ 上 $\sqrt v X_D$ 的条件密度，以纯噪声 $\gamma_D$ 为参考。对固定 $a\ge1$，某个 $B$ 一致给出
$$
         E\int(f_v^a+f_v^{-a})\,d\gamma_D
                        \le \exp\{C_a(1+v^B)\},\qquad v\ge1.        \tag{3}
$$
这里要对贴边资料作**真实平均**，没有逐个钉扎全部贴边位置。

给出原格细节。只在 $(T_0,Y')$ 支撑离 $D$ 至少 $\delta r$，$0<\delta\le c_0$ 时，[任意外角下的正负矩 (4)](../entropy/taper.md#相对纯噪声)给出右侧再乘 $\exp(C_a v\delta^{-p})$ 的逐条件界，某个 $p<3/2$。确实按该文 (1)、[全正单臂界](../../large-charge/arm.md)及 H，单点全正磁化至多 $C(\chi_r/r^3)^{1/2}\delta^{-p/2}$，取整到格距一时用平凡界。先给真外角，再混合即可。

用[观测和补充读数交换 (3)、薄带递推 (5)](../exit/fock.md#观测和补充读数的交换)。令 $H_v(D)=E\|f_v\|_{L^2(\gamma_D)}$。把 $D=D_0$ 依次加厚到 $D_k$，第 $k$ 次向外加宽 $\delta_k r$，$\delta_k=c_1(1+k)^{-2}$，$c_1$ 使总厚度小于 $c_0r/2$。只做到 $n=\lfloor c_2\sqrt r\rfloor$，保证每层宽度至少两格。对 $v\ge4$，精度不超过二的 $Y'$ 保持 $T_0$ 不动，上述递推给
$$
     \log H_v(D_k)
        \le C(1+v^B+v\delta_k^{-p})+\tfrac12\log H_v(D_{k+1}).
$$
具体先把 $D_{k+1}\setminus D_k$ 上的基础报告转成补充报告，对内片和薄带的补充精度用对数凸性各乘二后平均。内片再转掉自己的基础报告，补充精度至多 $2v+2$，与剩余报告有 $\delta_k r$ 的距离。薄带一项的精度至多四，恢复全表及扩大目标后用 $H_v(D_{k+1})$。末项 $\log H_v(D_n)\le Cvr^3$ 只用自旋有界，故对数递推得 $H_v(D)\le\exp(C(1+v^B))$。用同文 (2) 的整数次 Hölder 和[高斯反超收缩](../screen/erase.md#将高矩化为一次混合范数)以固定倍增精度的 $H$ 控制正负矩，便得 (3)。

## 从一阶磁响应到整片密度差

记 $e_D(\theta)=E|E[X_D\mid T,Y]-E[X_D\mid Y]|^2$，这里期望固定 $\theta$。以 $p_D(t,\cdot),p_D$ 表 $Z_D$ 给定 $(T=t,Y)$、仅给定 $Y$ 的密度。对于任意 $q>2$、$0<\alpha<1$，
$$
   E\left[\int\|p_D(t,\cdot)-p_D\|_{L^q(\gamma_D)}^2
                                      dP(t\mid Y)\right]
       \le C e^{C u^{B'}}\left(\int_1^2 e_D(\theta)d\theta\right)^\alpha.        \tag{4}
$$
以下每次增大 $B'$ 只依赖固定指数及几何。

固定 $\theta$，先给片外的其余基础表 $W$。记 $f_{t,v},f_v$ 为另给或不给 $T=t$ 时 $D$ 片在精度 $v$ 的密度，$g_v=f_{t,v}-f_v$。这些密度按 $(W,T)$ 真实平均后有 (3)。在[单片 Fisher 插值](../report/sample.md#一片的相对-fisher-信息)中，(3) 的平均版已够。确实将该文的高斯转动 Poincaré 逐份用于 $f_{t,\theta}/f_\theta$，再对 $(W,T)$ 作 Hölder，每个出现的固定阶正负矩因子都有任意固定阶外层矩。于是对任意 $\eta<1$ 接近一，
$$
         E_{W,T}\|g_\theta\|_2^2\le C_\eta e_D(\theta)^\eta .
$$
为明确幂次，$1<b<2$ 时梯度的 $L^b$ 范数至多为 $J_t^{1/2}\|f_{t,\theta}^{1/2}/f_\theta\|_{2b/(2-b)}$，$J_t$ 是该文的相对 Fisher 信息，$E_{W,T}J_t=\theta e_D(\theta)$。转动、减去常数一、乘回密度后，任意 $1<b'<b$ 的 $\|g_\theta\|_{b'}$ 至多为 $J_t^{1/2}$ 乘有全部外层矩的因子。插值到四阶再用 Hölder，$b'$ 可任意逼近二。

Hermite 系数的对数凸性在整个 $L^2(dP(W,T)d\gamma_D)$ 上仍适用。以 $\theta$ 和 $V=\theta(v/\theta)^{1/(1-\eta)}$ 插值到 $v\ge\theta$，由 (3) 得
$$
      E_{W,T}\|g_v\|_2^2
          \le C_\eta\exp(C_\eta v^{B/(1-\eta)})\,e_D(\theta)^{\eta^2}.
                                                                    \tag{5}
$$
用 $L^k$ 高矩再作插值，左端二阶可换成任意充分接近二的稍高阶，幂次损失任意小。

在纯噪声参考下，把 $(Y_D,Z_D)$ 正交组合为精度 $\theta+u$ 的表与纯噪声。用上标 $*$ 表示按此组合拉回，$y=Y_D$。则
$$
 p_D(t,z)-p_D(z)=
      \frac{g_{\theta+u}^*(y,z)}{f_{t,\theta}(y)}
       -\frac{f_{\theta+u}^*(y,z)g_\theta(y)}
                       {f_{t,\theta}(y) f_\theta(y)} .
$$
在 $dP(W,T) f_{t,\theta}(y)d\gamma_D(y)d\gamma_D(z)$ 上用 Hölder。由 (3)、(5)，左端的二阶矩至多是 (4) 右侧固定 $\theta$ 的版本，幂次可任意接近一。若要 $q>2$，先把 $u$ 换成 $(q-1)u$，再只在追加报告的 $z$ 坐标降精度。两项密度同受高斯超收缩，故 $z$ 上直接得 $L^q$。对 $\theta$ 用凹性即得 (4)。

## 层上求和

按边长 $r$ 的格胞铺满各带，边界胞截断即可。直径至多 $Cr$ 的局部函数只触及有界多个胞。把[重叠差分 (1)](difference.md#后验试验)的 $\mathcal A$ 取为所有这样的胞邻域，则 $D(S)$ 始终在 $O(r)$ 格盒中，所有 $S$ 的总数至多 $C N^3$，包括不同带的重数，且每个格点只在有界多个 $S$ 中出现。在该文的 (1) 中，$K_S$ 的全部固定阶矩有 $e^{C(1+u^B)}$ 上界，$J_S$ 的全部固定阶矩也有同样上界，均由 (3) 得到。故 (4) 中再把 $\alpha$ 减小任意一点即有
$$
         E[K_S J_S]\le C_\alpha e^{C_\alpha u^{B_\alpha}}
                       \left(\int_1^2 e_S(\theta)d\theta\right)^\alpha .
$$
按[整端平方信息 (1)](../tilt/information.md#整个终端的平方信息)，
$$
          \sum_{j,S}\int_1^2 e_S(\theta)d\theta
                    \le C I(T:X)\le C'
$$
最后一步用 H 与正比例间隙。对 $O(N^3)$ 项用凹性，再除以 $m$，取 $\alpha>1-\epsilon/3$，即得 (1)。无限图可在一张包围缓冲邻域的真层上使用条件比较，或把终端先投到有限分割。各投影范数只须对有界柱函数取上确界。

## 只用 W 的固定秩版本

可改取 $T$ 为固定有限字母，例如[单盒反例的两枚位](../tilt/bit.md#贴近真盒的壳)。删去 H 后，仍保留逐点基础表 $Y$。对每个边长 $r$ 的胞，追加表只读固定个与格距无关的方向，每个方向的系数二范数至多一、逐点模至多 $C r^{-3/2}$，仍作用于 $X$，各自在本胞内。每胞方向先取正交组，或把固定重叠矩阵的算子范数吸收入 $u$。此时 (1)、(2) 对所有这些胞上的同一类局部函数和成立。

确实对每胞选中的正交方向，在基础白噪声中也作同一正交分解，未选方向全放在 $W$ 中。各局部组的信号 $V$ 至多为固定个体磁窗的向量。由[严格次二次增压](../arm/power.md#结果)，$E\exp(b|V|^2)\le\exp(C(1+b^{B_0}))$ 对所有 $b\ge1$ 成立。对任意已有资料，先给出 $V$ 后的移位高斯密度的正负矩有 $\exp(C_a v|V|^2)$ 上界。条件混合时用 Jensen，故 (3) 在此直接成立，甚至不用终端间隙。在 (4) 中 $e_S$ 只读选中方向，故平方和仍由原整表上界控制，$I(T:X)$ 换成 $\log\#T$ 即可。

这里 (1) 不包含相隔无界多个胞的局部函数的乘积，也没有把完全真角的投影压到 $\mathcal V_j$。要从 (2) 推出单盒恢复，仍须处理这部分。
