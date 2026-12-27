# 外圈的似然异常只按面积与厚度收费

**研究推导，待复核。** 取[薄外圈](thin.md)的 $r,w,W,M,g,y,v$。仍用[两动点的共同距离 (1)](signed.md)，不需要预设任何固定参照的带。给当前层 $\iota$，置
$$
         B_\iota(\lambda)=\mu_\iota
                  \big\{|g_{\iota,B_{\lfloor\mathscr L^2\rfloor}}|
                                                      >d^\lambda\big\}.
$$
$\mu_\iota$ 是两份全表律的等权混合，$g$ 是相应有限表下的标签后验均值。给定标签先抽该侧的真样本和私有记录。设 $0<\theta,\epsilon<y/10$。则
$$
 \boxed{\quad
      \mu_\iota(O_\theta)
        \le C d^{-2y-v-2\theta-2\epsilon}
                 \max_{0\le j\le J}B_{\iota+j}(\theta+\epsilon)
                  +d^{4M},\qquad
             J=\lceil\log_b(1+2r)\rceil .
       \quad}                                                       \tag{1}
$$
要求 (1) 所指各层均可用。$\epsilon$ 可在 $M$ 后任取小固定数。$\theta$ 与 $\theta+\epsilon$ 之间的损失不含一个固定的面积幂。

## 逐档揭露

按[稀疏补读 (1)](../equator/sparse.md#每一档都保留完整报告环)取 $I_0=W,\ I_{j+1}=\pi(I_j)+B_{10 m_* H}$，$\pi$ 为父位，$m_*$ 为固定档数上限，$H=\lceil C_M\mathscr L\rceil$。先给第 $J$ 层 $I_J$ 的字母，逐层依次补回 $I_{J-1},\ldots,I_0$ 的全部字母，每次保留已有资料。固定边长 $H$ 的网格组及各层顺序。顶层支在半宽 $C_b H$ 内，所有补读次数至多
$$
              C\sum_{j=0}^{J-1}\mathcal N(W,b^j H)
                                          \le C r^2w .               \tag{2}
$$
例如当 $b^jH\le w$ 时按 $C r^2w/(b^j H)^3$ 支付，往后按 $C(1+r/(b^j H))^2$ 支付。取多项式对数个位置的同一网格组为一批。

本次增读 $U$，旧资料 $Z$，本次网格组周围 $4H$ 内这一层的旧资料 $Z_0$。由[实际增量 (2)](../equator/excision.md#每条路径留下同一个粗盒)，
$$
           |g_{ZU}-g_Z|\le 4(|g_{Z_0 U}|+|g_{Z_0}|)+E_{Z,U},
                   \qquad E_\mu E_{Z,U}\le C e^{-cH}.
$$
该式的证明只用两侧各自完整环的平均分隔、高层仅由已给层共同生成及两侧的条件积比较，故在两条实际链上同样适用。局部 $g$ 都是预定表上的固定函数，只读所在第 $j$ 层半宽 $C_bH$ 内的输入及本次私有数。将顶部的 $g$ 单列。令 $Z_*$ 为最后全部资料。取 $C_M$ 足够大，除质量 $d^{8M}$ 外，全部余项之和小于 $d^{6M}$。

## 不能为每个位置都付大增量

每份局部 $g$ 在本层混合二阶至多 $C (1+H)^a d$，由[数据处理](../equator/overlap.md#实际假设和距离)。因此 $\{|g|>d^{5y}\}$ 对应位置在每侧概率至多 $d^{3/2}$。在同一层选任意 $k_0$ 个中心互距大于 $d^{-\epsilon/10}$ 的这类事件。在半宽 $d^{-\epsilon/20}$ 的各壁上用[真实二阶起步 (4)](../equator/remainder.md#一枚外部乘子)，各费用不超过 $d^{2/3}$，再[同时切盒](../transmission/finite.md#一份真场上的多盒)。私有资料的祖先格胞两两互离，这里只对同层做乘积。于是存在一层有这样 $k_0$ 个大增量的概率至多
$$
                      C J (C r^2 w d^{2/3})^{k_0}<d^{8M}
$$
只需 $k_0$ 足够大。

在余下样本上，各层这种位置由不到 $k_0$ 个半宽 $d^{-\epsilon/10}$ 的盒覆盖。每个中心至多固定多次被选，因各档的网格预定。故所有层这种局部 $g$ 合计至多 $C k_0 J d^{-3\epsilon/10}\le d^{-\epsilon/2}$ 个。其余位置的增量之和按 (2) 至多 $C r^2 w d^{5y}=o(d^\theta)$。因而
$$
       |g_{Z_*}|>d^\theta/16
         \quad\Longrightarrow\quad
         \text{至少一份局部或顶部 } |g|>d^{\theta+3\epsilon/4},
                                                                    \tag{3}
$$
仍允许上述例外。即使局部位置的实际取值受更早记录影响，全部函数及位置名单仍在抽样前确定。

## 两次取条件平均

对任一子记录 $Y$ 和包含它的 $X$ 有 $g_Y=E_\mu[g_X\mid Y]$。若 $|g_Y|>u$，则 $E_\mu[\mathbf1_{\{|g_X|>u/2\}}\mid Y]\ge u/2$。$O_\theta$ 上 $|g_W|>d^\theta/4$，故
$$
             \mu_\iota(O_\theta)\le 8 d^{-\theta}
                              \Pr_\mu(|g_{Z_*}|>d^\theta/16).
$$
对 (3) 右端每个位置，局部资料均由该层半宽 $C_b H$ 的字母通过共同核生成。包含其全部输入的平移 $B_{\lfloor\mathscr L^2\rfloor}$ 及私有数作 $X$，标签后验只需该表字母，私有核相同。因此该局部事件的概率至多
$$
                 C d^{-\theta-3\epsilon/4}
                                     B_{\iota+j}(\theta+\epsilon).
$$
位移不改界。用 (2) 求和及预留的余项，得到 (1)。这一步只在所有局部增量都列好之后才把外圈换成最终资料，未将标签后验当作逐样本单调量。
