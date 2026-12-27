# 同时删去许多小盒后的有号偏差

**研究推导，待复核。** 取[对数盒峰 (2)](../rarity/peak.md#只留下很小的事件)的 $p=p_{-k},q,\mu,\Gamma,\pi,\lambda$，$\mathscr L=\log(e/d)$，$H=b^k\asymp d^{-\varepsilon}$，$0<\varepsilon<1/(1000(1+a))$，$a\ge4$，$1<\rho<2$。取 $0<\theta<\varepsilon/100$，$\lambda\ge d^\theta$。将 $\Gamma$ 从粗层经 $k$ 步共同正通道拉到细层，记
$$
             f(y)=\Pr(\Gamma\mid Y=y).
$$
这里将通道的私有数全部平均。取 $\Lambda$ 包含所用全部细祖先，允许再加任意多有限位置。本页只对距中心至多 $H^{6/5}$ 的部分删改。记 $g_S=(p_S-q_S)/(p_S+q_S)$，其中 $S\subset\Lambda$。不用[真角高磁带](../rarity/transfer.md)。

## 同时删孔

给定 $0<\sigma<1$，$\tau=(1-\sigma)/4$，$w=\lfloor H^\sigma\rfloor$，$h=\lceil C_0\mathscr L\rceil$，$C_0$ 充分大。选任意一批**预定**互不交叠的立方盒 $D_i\subset B_{H^{6/5}}$，边长不大于 $w$。每个 $D_i$ 要有完整的报告护环 $W_i=(D_i+B_h)\setminus D_i$，且 $D_i\cup W_i\subset \Lambda$，$W_i\cap D_j=\varnothing$ 对所有 $j$。护环可彼此相交。置 $S=\Lambda\setminus\bigcup_iD_i$。有
$$
 \boxed{\qquad
   \big|E_\mu f(g_\Lambda-g_S)\big|\le C\pi H^{-(1-\sigma)}.
   \qquad}                                                        \tag{1}
$$
实际还可以在左端的积分号下加任意只读 $S$ 的模一测试。这里估计的是**先平均孔内填法后**的差，未对差的绝对值逐样本取均值。

先说明 $f$ 的一项常数。按[固定概率核 (11)](../relative/step.md#只用固定概率通道)、[实际逐档核 (6)](../interior/ladder.md#固定的正向更新)及[有限内部群](anchor.md#选择有限内部群)，可在选大奇数 $b$ 时使改动一个子位给父位核的总变差至多 $b^{-2}$。确实一位改动的输入增量至多 $C b^{\Delta-3}$，$\Delta<3/4$，窗、标记、定标共同常数及导数界先定。每个子位只有一个父位。若改一枚细字母，以最大耦合逐步向上，受影响的末层字母至多一枚，其核改变的总变差至多 $H^{-2}$。其余末层未动且在给定细表后独立。最后一层的单字母概率有固定正底，故逐末层输出乃至取事件求和都有
$$
                  |\log f(y)-\log f(\widetilde y)|
                    \le C H^{-2}\#\{i:y_i\ne\widetilde y_i\}.
                                                                    \tag{2}
$$
$\Gamma$ 非空，故 $f$ 严格正。此上盖需要固定通道沿用同一个定标，不对 $p,q$ 各自重新估计方差。

更一般，将 (2) 的起点换成第 $j$ 层。任一边长 $w$ 的细盒在第 $j=\lceil\log_b w\rceil$ 层至多影响八枚字母。第 $j$ 层其它字母的条件分布不变，故不必估计这八枚字母各自改变的概率。先固定其余的第 $j$ 层字母，再将两种输入下的各自分布平均，有
$$
             |\log f(y)-\log f(\widetilde y)|
                    \le C (w/H)^2
                 \qquad\text{若只在一只边长 }w\text{ 的盒上不同}.
                                                                    \tag{2a}
$$
此处 $b$ 固定，可以将 $b^2$ 收入常数。因而 $w$ 可以取到 $H$ 的任意严格小于一的幂。

### 孔内的条件律

在 $P=p,q$ 各自的律下，令 $P_i$ 为给出 $W_i$ 后 $D_i$ 的条件核，记
$$
                F_P=E_P[f\mid Y_S],\qquad
                   \widehat F_P=\int f(Y_S,z)\prod_i P_i(dz_i).
$$
由[整环分隔](../relative/matched.md#结果)及[追加部分资料](../interior/mask.md#条件总变差)，取 $C_0$ 足够大，有
$$
                     E_P |F_P-\widehat F_P|\le d^{10}.             \tag{3}
$$
这是在顺序补孔中逐次替换真实条件核，保留每个 $W_i$。前面已补的所有孔都在本环以外。各步在真实历史的平均条件总变差至多 $C(1+w+h)^C e^{-c h}$，步数至多 $C H^{18/5}$。末端在环外不必是正则几何，也不按 $|\Lambda|$ 收费。

将 $\widehat F_p$ 中的孔核逐项改成 $q_i$。每一步给出其余孔后，$f$ 对剩下这一个孔的所有取值的最大最小比不超过 $e^{C(w/H)^2}$，故这一步的两个均值之比及其反比都至多为 $1+C (w/H)^2 a_i$，其中
$$
                      a_i=d_{\rm TV}(p_i,q_i).
$$
对其余孔平均再相乘得
$$
              \left|\log\frac{\widehat F_p}{\widehat F_q}\right|
                            \le C (w/H)^2\sum_i a_i .          \tag{4}
$$
注意 $a_i$ 是 $W_i$ 的函数，未用理想补孔的样本去作下一处的检验。

### 三处可能的大值

有
$$
       E_{\mu_{W_i}} a_i^\rho
                     \le C E_{\mu_{W_i D_i}}|g_{W_i D_i}|^\rho
                     \le C d^\rho (1+w)^{a\rho}.                   \tag{5}
$$
确实在 $|g_{W_i}|\le1/2$ 时把两份条件核都写成对 $\mu(D_i\mid W_i)$ 的密度，差至多 $C(|g_{W_iD_i}|+|g_{W_i}|)$，余下只须用 $a_i\le1$。塔式、Jensen 及[共同参照 (1)](../rarity/peak.md#同一参照下的任意对数长度)给出 (5)。

称 $a_i>d^{1/40}$ 为大值。每个大值在两侧的概率均至多 $C d^{39\rho/40} H^{a\sigma\rho}$。排除一个 $\mu_S$ 质量至多 $C d^{2\rho-1/5}$ 的例外后，所有大值的中心都能由三只半宽 $H^{\sigma+\tau}$ 的盒覆盖。与[同时挖孔](puncture.md#同时挖多孔)一样，若盖不住就能选出四个互距至少 $H^{\sigma+\tau}$ 的大值。对任一预定四元组用[多只真盒 (4)](remote.md#三只以上互离的盒子不需三以下的传播)，每端外壁半宽 $H^{\sigma+\tau}/32$，把任意幂余项取到 $d^{10}$。至多 $C H^{72/5}$ 组，合计至多
$$
              C H^{72/5+2a\sigma\rho}d^{39\rho/20}+O(d^{10})
                         \le C d^{2\rho-1/5}.
$$
固定律一端取同一多盒估计的极限形式。若孔大小不一，按边长的二倍档分别应用以上证明。每一档边长 $v/2< s_i\le v\le 2w$，将覆盖半宽相应改为 $\max(v,h)H^\tau$，壁宽为此数的三十二分之一，(4) 的单孔费用也相应改为 $C(v/H)^2a_i$。四元组总数的上盖不变，因每份只取同一档内的四个。大值的 $D_i$ 互不重叠，半宽 $h$ 的护环不含其它孔，故每档至多 $C H^{3\tau}$ 个大值。全部孔数至多 $C H^{18/5}$。由 (4)，在例外以外
$$
             \left|\log\frac{\widehat F_p}{\widehat F_q}\right|
                \le C (w/H)^2\big(H^{3\tau}+H^{18/5}d^{1/40}\big)
                \le C H^{-(1-\sigma)}.                                      \tag{6}
$$

给定 $Y_S$，标签 $+1,-1$ 的条件概率为 $(1\pm g_S)/2$。因而
$$
       E_\mu[f(g_\Lambda-g_S)\mid Y_S]
                            =\tfrac12(1-g_S^2)(F_p-F_q).
$$
$(1-g_S^2)d\mu_S$ 同时被 $2p_S$ 与 $2q_S$ 上盖。用 (3) 换得 $\widehat F_p,\widehat F_q$，在例外以外用 (6)，所得一阶至多
$$
          C d^{10}+ C d^{2\rho-1/5}
                  +C H^{-(1-\sigma)}(p(\Gamma)+q(\Gamma)+d^{10}).
$$
由[峰值的质量 (2)](../rarity/peak.md#只留下很小的事件)得 (1) 及所述有测试的加强。允许每个预定 $S$ 单独使用，也允许按与样本无关的随机数先选 $S$。

## 粗测试的整个支撑都可删去

取 $j=\lfloor \sigma k\rfloor$，网格按 $b^j$ 格胞的真实分块。在每个格胞留宽 $2h$ 的外界面，其余整个内盒删去。只取与 $f$ 所用最细位置相交的那些格胞，$\Lambda$ 预先留足余量。因[主窗与全部辅助窗都在严格内侧](../interior/ladder.md#固定的正向更新)，生成第 $j$ 层这一枚字母时，所有最细祖先都落在本格胞内部距外面至少 $c b^j$ 的位置，$c>0$ 与 $j$ 无关。用的是最后一次合并时的余量，整座子胞都可以放进去。故 $S$ 与 $f$ 的全部真输入**分离至少 $c' b^j$**。仍有
$$
                    \epsilon E_\mu[f g_S]
                         \ge (\lambda-C H^{-(1-\sigma)})\pi ,
$$
其中 $\epsilon$ 为粗峰符号。这里没有在给定 $S$ 后声称 $f$ 近于常数。保留层可包住每个粗测试输入区，外侧仍可保留大量资料。

## 只剩薄层时地方坏点可以全部避开

取 $\Lambda\supset B_{2H^{6/5}}$，再取 $0<\theta<\min(\sigma,1-\sigma)\varepsilon/20$。对 $|i|_\infty\le H^{7/6}$，给一张预定的地方坏事件表 $B_i$，每项只读 $i+B_{\mathscr L^{C_1}}$，并有
$$
                 \mu(B_i)\le d^{\rho-1/50}.
$$
允许每点 $\mathscr L^{C_1}$ 种检验。对[三种检验](../trial/pair.md#三种检验)中地方项可用此上盖，所用 $t$ 取足够小的固定 $d$ 幂、$\gamma_0$ 足够近 $\rho$。有一组上述孔，使保留的 $S$ 在 $B_{H^{7/6}}$ 内只由三组等距格面厚 $O(h)$ 的并给出，且
$$
 \boxed{\begin{aligned}
      \epsilon E_\mu[f g_S] &\ge \tfrac34\lambda\pi,\
      \Pr_\mu\big\{\exists i:\ |i|_\infty\le H^{7/6},\
            B_i,\ \operatorname{dist}_\infty(i,S)\le H^{\sigma/3}
                       \mid \Gamma\big\}
                          &\le C H^{-\sigma/2}.
 \end{aligned}}                                                     \tag{7}
$$
$\epsilon$ 为同一峰值符号。第一行对下述所有网格位移都成立，由 (1) 和 $E_\mu[\epsilon f g_\Lambda]\ge\lambda\pi$。第二行的概率在真实联合样本上计算。

用周期 $w+2h$ 的平移网格，填上每个基本块中央的边长 $w$ 盒为孔，只取完整落在 $B_{H^{6/5}}$ 的孔。对坏事件表按前面的四盒方法取半宽 $H^{\sigma/4}$ 的覆盖。总例外费用仍至多 $C d^{2\rho-1/5}$，因为 $H^{14}\mathscr L^{4C_1} d^{2\rho-1/25}$ 已足够。在任一余下样本上，先将全部坏点盖进三只这样的盒，再对三维位移均匀取值。任一覆盖盒碰到保留层的 $H^{\sigma/3}$ 邻域的概率至多
$$
                   C (H^{\sigma/3}+H^{\sigma/4}+h)/w .
$$
由于 $\Gamma$ 和位移无关，可先给出真样本及 $\Gamma$ 再平均位移，例外费用除以 $\pi$ 即可。选取一次确定位移，得到 (7)。

(7) 第一行的偏差仍在**全部保留字母的联合律**上。补孔后每层的已读环不能替代整盒所有报告。把[地方支配下界](../trial/bound.md)用于未穿孔的原表时，仍须处置那些远离保留层的坏点。本页未从 (7) 直接得到穿孔表的相同下界。
