# 固定有限个大荷的联合分离核

**条件定理，研究推导待复核。** 取[真谐波与实净流](harmonic.md)的临界 XY 条件，即零场自由 $\beta_\chi$，非零全格距共形磁极限，$1/2<\Delta<1$，标准柱曲率一致有界和单盒 (P)。下文原下界路线另用[多球面磁点阵](../thermal/multipole.md)的条件，包括非高斯及[自由域旋转夹逼](../thermal/oblique.md#自由域的旋转夹逼)。[多点流律](many.md#消去自由域旋转条件)已去掉这些附加条件。

固定互异有限点 $x_i$，$1\le i\le m$，$m\ge2$。每个正整数 $k$ 取整数 $n_i=n_i(k)$，满足
$$
                 \sum_i n_i=0,\qquad n_i/k\longrightarrow b_i\ne0 .
$$
每枚外荷先用真格点 $z^{n_i}$ 除以本荷 $u_{|n_i|}(R)$，固定 $k$ 先按全格距取连续核。$Z_k(F)$ 记插入 $\exp(\sqrt k X(F))$ 的读数，即[真源 (1)](harmonic.md#结论)取 $h=-i\sqrt k F$。只除以零荷零偏置的真空配分。对支在去点有限图的任意实光滑紧支一形式 $F$，有
$$
   \boxed{\quad
      \lim_{k\to\infty} k^{-3/2}\log Z_k(F)
         =\max_{\operatorname{div}v=\sum_i b_i\delta_{x_i}}
                       \{v(F)-\mathcal E(v)\}=\Lambda(F).
       \quad}                                                       \tag{1}
$$

$\mathcal E$ 是[逐点扣除对数的有限部分 (1)](end.md#两种截断)，采用[平面压强](stereo.md)的 $c_*$。上界只需第一组条件。特别 $F=0$ 给所有高荷初级联合核的首阶对数，无需按任意一种先后顺序融合各点。

## 在每个球上容许三种端词

令 $j_i=|n_i|$。固定小 $r>0$，球 $B_{2r}(x_i)$ 互离，避开 $F$。局部词用以 $x_i$ 为心、半径 $r$ 为单位的标度。记
$$
 P_i=r^{L_{j_i}}O_{n_i}(x_i),\qquad
 S_i=\prod_{\alpha=1}^{j_i}
           r^\Delta O_{\operatorname{sgn} n_i}(x_i+r\omega_{i,\alpha}).
$$
$S'_i$ 另有一份方向，要求真正出现的全部普通点互异。以下加号拼接磁词，负号表示磁词共轭。取每处的词为
$$
                 P_i,\qquad S_i,\qquad S_i+S_i'-P_i .               \tag{2}
$$
对任一这样的合并表 $A$，用 $T_F(A)$ 记其带偏置读数，保留所有标度因子。任给[允许势](end.md#两种截断) $\psi$，可要求在无穷远附近为零。取 $r$ 足够小，使势在 $B_{2r}(x_i)$ 内已为相应对数加常数。则
$$
   \limsup_{k\to\infty} k^{-3/2}\log\sup_A T_F(A)
                      \le \mathcal K_\psi(F)+B\log r.               \tag{3}
$$

证明时先取 $0<\eta<1/10$。用光滑 $\psi_{r,\eta}$ 把 $B_{(1+2\eta)r}$ 内的势改成常数 $\psi_i(r)$，在 $(1+3\eta)r$ 以外不改。过渡带中原势离常数为 $O(\eta)$，导数一阶上界 $C/r$ 即可。由[精确 Ward](harmonic.md#结论)，改用 $F+d\psi_{r,\eta}$ 读数，原值等于新值乘
$$
                    \exp\left(\sqrt k\sum_i n_i\psi_i(r)\right).
$$
先在原格对半径 $(1+\eta)r$ 的各球取分隔角条件。各球内核独立，偏置全在外部。按[真角预测 (1)](boundary.md)各内核只付 $C_\eta$ 乘 (2) 在半径 $(1+\eta/2)r$ 的径向范数。每个范数至多 $e^{C j_i\log(2+j_i)}$，由[三种端词](segment.md#三种端词)在对数时间 $(1+j_i)^{-2}$ 处的范数界与后续无场收缩。该步包含一枚反号真荷及两倍普通磁腿的第三种词。普通点间距离无需下界。对固定 $k$ 及每份互异点表先去格距，所得上界与点表无关，故可对连续读数取上确界。若要送薄壳到球面，也允许普通点在柱时间 $(1+j_i)^{-2}/4$ 以内，先取 $k$ 充分大。

其余条件配分比按[任意外角三次上界](wall.md)，取 $s=\sqrt k$。可在一张固定大盒壁再条件化，全部支撑和修改的势都留有正空隙。于是 (3) 左端至多
$$
    \sum_i b_i\psi_i(r)+c_*\int_{\Omega_r}|F+d\psi|^3+C\eta .
$$
令 $\eta\downarrow0$，右端其余两项由[截断公式 (2)](end.md#两种截断)恰为 (3) 右端，因为 $F$ 在所去小球中为零。总共只用有限多个端。特别
$$
       T_F\Big(\sum_i P_i\Big)
                       =r^{\sum_i L_{j_i}} Z_k(F),\qquad
             k^{-3/2}\sum_i L_{j_i}\longrightarrow B .
                                                                    \tag{4}
$$
对 $\psi$ 取下确界即得 (1) 上界。

## 把每处换一次

写 $dS_i$ 为独立的球面概率面积，$p_i(S_i)=T_0(P_i-S_i)$。于是 $\int p_i\,dS_i=B_{j_i}^{\rm mag}$，即[球面重叠](overlap.md#严格球面)的 $B_{j_i}$，上标只为与费用常数区别，有 $|\log B_{j_i}^{\rm mag}|\le C j_i\log(2+j_i)$。记
$$
        N=\int T_F\Big(\sum_i S_i\Big)
                                \prod_i p_i(S_i)\,dS_i .
$$
对任一固定的其它端表 $R_0$，各处取第一或第二种词。由[定向数 Gram 等式 (2)](bridge.md#和方向带全部偏置)，
$$
 \begin{aligned}
     \left(\int p_i(S_i) T_F(S_i+R_0)\,dS_i\right)^2
              &\le T_F(P_i+R_0)\,D_i(R_0),\\
     D_i(R_0)&=\iint T_0(S_i-S_i')\,
                    T_F(S_i+S_i'-P_i+R_0)\,dS_i dS_i'.             \tag{5}
 \end{aligned}
$$
两份定向数的源为 $P_i+R_0$ 和 $2S_i-P_i+R_0$，偏置均为所用剂量之半。原格单位照[两次移端 (3)](bridge.md#和方向带全部偏置)配给。先在薄体层做 (5)，两次出现的每枚活动标签都只是一荷，$4\Delta<3$ 使最近点估计可积。再趋于严格球面，用 (3) 证明中固定 $k$ 的统一上盖，另一因子 $T_0(S_i-S_i')$ 由 Wick 控制。具体每个配对只要积分一个 $|\omega-\omega'|^{-2\Delta}$，方向概率给出固定常数。因此按[面上平均的次序](bridge.md#面上平均的次序)传递，并有
$$
       \limsup_k k^{-3/2}\log\sup_{i,R_0} D_i(R_0)
                  \le \mathcal K_\psi(F)+B\log r .
$$
这里 Wick 配对数至多 $j_i!$，对首阶无贡献。

令 $N_i$ 为前 $i$ 处用 $p_h(S_h)\,dS_h$ 加权的 $S_h$，其余用 $P_h$ 的读数。对先前积分用 Cauchy，(5) 给
$$
       N_i^2\le N_{i-1}\left(\prod_{h<i} B_{j_h}^{\rm mag}\right)
                                      \sup_{R_0}D_i(R_0).
$$
由于 $N_m=N$，递推即得
$$
  \liminf_k k^{-3/2}\log N_0
       \ge 2^m\liminf_k k^{-3/2}\log N
                     -(2^m-1)(\mathcal K_\psi(F)+B\log r).          \tag{6}
$$
证明只要求 $m$ 固定。

## 多组变量的容量

记 $\sigma_{i,r}$ 为实际 $i$ 球的概率面积。令 $C$ 为对核 $T_F(\sum S_i)$ 的每枚普通磁腿给正权，取加权积分再除以全部单腿权的几何平均积，最后对这些权取下确界。则
$$
        N\ \ge\ C\prod_i
          \left(\frac{e^{-j_i}j_i^{j_i}}{j_i!} B_{j_i}^{\rm mag}\right).
                                                                    \tag{7}
$$
逐步说明[两组变量同时收缩](../insertion/polar.md#两端同时放入)在这里的用法。每一端有 $j_i$ 次齐次右稳定的外多项式，底为 $dS_i$。因同时转动不变，归一后每条腿边缘恰为 $\sigma_{i,r}$。中央仍须用含一切次数的多项式，各球分用自己的变量，正荷和负荷球在两侧，任何单项式只要求两侧的**总**次数相等。

把外端多项式放在各自中央变量的对侧。外端合起来也平衡，因为 $\sum n_i=0$。对任一球面分割，胞 $D$ 的两份变量赋相同权 $j_i\sigma_{i,r}(D)$，收缩系数为 $1/\sigma_{i,r}(D)$。应用[克隆消元](../insertion/polar.md#由克隆消去得到阶乘)，输出只读中央第 $i$ 组恰有 $j_i$ 条腿的项。放低原容量时只留这份多次数，因而至多损失 $\prod_i j_i!$ 的计数因子。逐端外容量由 Jensen 在常数一处给出，其余数值正是 (7)。若下确界在同一组上要求权相同，所得值只会更大。固定 $k$ 下各球上同号点可同时靠近，中央指定次数的核由 (3) 证明中的固定荷估计有界，外密度可积。可按原文先在互异位置用独立点表逼近，再令分割穷尽。没有要求先截去无关次数后仍稳定。

## 回收有限部分

任取[有限部分对偶](end.md#保持纯径向端的逼近)中的光滑试场 $v$，再取足够小的 $r$，使每个 $B_{2r}(x_i)$ 内均为纯径向。将 $v$ 只留在 $\Omega_r$ 上，其散度恰为 $\sum_i b_i\sigma_{i,r}$。由[多球面容量下界](../thermal/multipole.md#结论)与 (7)，
$$
      \liminf_k k^{-3/2}\log N
        \ge v(F)-a_*\int_{\Omega_r}|v|^{3/2}
        =v(F)-\mathcal E(v)+B\log r .
$$

此处已用 $\sum j_i=O(k)$，所以固定 $r$ 时全部普通腿的 $r^\Delta$ 对首阶无贡献。代入 (6) 并按 (4) 改回单位二点，
$$
    \liminf_k k^{-3/2}\log Z_k(F)\ge
       2^m[v(F)-\mathcal E(v)]-(2^m-1)\mathcal K_\psi(F).
$$
所有 $\log r$ 项恰抵消。试场与势可以独立选择，只须最后共用一个足够小的 $r$。两边分别用[对偶 (3)](end.md#两种截断)即得 (1)。在 $\log$ 中约定零值为负无穷，下界也保证每个固定构形的纯磁核在充分大的 $k$ 为正。
