# 跨棱、跨角及交叉面的荷改变量只读本片和给定圈

**原格研究推导，待复核。** 同[正距各片的条件积](netcharge.md#分类)。$S$ 为有限坐标矩形网，$\Gamma$ 为可数物理荷群，$\Lambda_S$ 为各室总和零的荷表。写
$$
           T^S_n=\sum_{\alpha\in\Lambda_S} t_\alpha M^S_{\alpha,n},
                   \qquad t_\alpha>0,\quad\sum_\alpha t_\alpha=1 .
$$
每张表上可用任意这样的权。$Q_{S,n}$ 是只读该表的[室荷判别](chamber.md#同一份标签)，值在 $\Lambda_S$ 中。在 $T^S_n$ 下这些值紧，每个固定标签都有正极限概率。以下全部相等或函数表示均以错误概率趋零为义，标签相等指在离散群中准确取同一值。

## 局部化

把 $S=D\sqcup V$，$D=U\sqcup J$，$U,V$ 正离。取一只坐标长方体 $B$，使
$$
           \overline U\subset B^\circ,\qquad
                       \overline V\cap B=\varnothing .
$$
也可用固定有限个长方体拼成的闭多面体，留同样的正余量。各张辅助层按[真实分隔](netcharge.md)取整。比如 $S$ 是单立方壁，$U$ 在一条棱或一个角的邻域内，$D$ 是相应的稍大片，$B$ 取中间尺寸的小立方体。亦可让 $S$ 为整张细分网格、$U$ 横跨相交的多张面。置
$$
    \rho:\Lambda_S\longrightarrow\Lambda_{S\setminus U},
        \qquad \rho(\alpha)=\alpha|_{S\setminus U},\qquad K=\ker\rho .
$$
取 $x,j,v$ 为 $U,J,V$ 的真角。则存在 $\Lambda_S$ 值的真角函数 $\ell_n(x,j), a_n(j,v)$，$\ell_n$ 取值在 $K$，使
$$
    \boxed{\qquad
          Q_{S,n}(x,j,v)=\ell_n(x,j)+a_n(j,v)
                   \qquad\text{在 }T^S_n\text{ 下以趋一概率}.
          \qquad}                                                  \tag{1}
$$
$\ell_n,a_n$ 均紧。给定 $j$ 后，$\ell_n$ 的每个固定 $K$ 值在 $T^D_n(dx\mid j)$ 下的条件概率紧离零，按 $T^J_n$ 读。可给 $\ell_n$ 加任一紧的只读 $j$ 的 $K$ 值函数，给 $a_n$ 减去同一函数。

在任一固定正点词的旧样本上，给 $j$ 后用 $T^D_n(dx'\mid j)$ 独立重抽 $U$，则
$$
     \boxed{\qquad
        Q_{S,n}(x',j,v)-Q_{S,n}(x,j,v)
                   =\ell_n(x',j)-\ell_n(x,j).
            \qquad}                                                \tag{2}
$$
若 $\mathbb R^3\setminus D$ 连通，则 $T^D_n$ 就可取普通真空律。特别是立方壁上一角或一棱的片及局部圈，$K$ 是一份 $\Gamma$，取内室方向读即得单个局部号差。这里无需 $U$ 为平片，也没有断言跨棱时每个局部号已由连续磁迹生成。

## 先在全体室荷上读条件积

对任两张合格层 $A\subset S$，有
$$
                  (T^S_n)_A\sim_{\rm u}T^A_n .
$$
每个粗号有细号实现，按室荷分类和可数求和截尾即可。若 $S=U\sqcup J\sqcup V$ 且 $U,V$ 正离，则
$$
             T^S_n\sim_{\rm u}T^J_n(dj)
                       T^{U\cup J}_n(dx\mid j)T^{V\cup J}_n(dv\mid j).
                                                                    \tag{3}
$$
这是[每张开面独立补孔后的条件积 (5)](netcharge.md#条件积与删孔可交换测度类)。那里选取的独立补孔律与全体室荷混合等价，给 $J$ 后逐个换等价的联合边缘即可。特别重抽后新样本仍与 $T^S_n$ 等价。条件积的任一边缘替换成普通真空时，须在该片连通余区或相应零号上使用，不能在有完整闭壁的片上随意换回。

## 在内外两壁分别读一个差

加读 $\partial B$，记 $Z=\partial B\setminus S$，$z$ 为其角，$E=S\cup\partial B$。在 $T^E_n$ 中给 $j$ 后按 $T^D_n(dx'\mid j)$ 另抽一份 $x'$，与全体其余变量独立。由 (3) 用于 $U$ 与 $V\cup Z$，改前和改后的全表都与 $T^E_n$ 等价。在
$$
     E_{\rm in}=(S\cap B)\cup\partial B,\quad
     E_{\rm out}=(S\setminus B^\circ)\cup\partial B,\quad S
$$
同时读室荷。每个原室 $C$ 的总号为它落在 $B^\circ$ 中的各分室号与落在 $B$ 外的各分室号之和。前者可只读 $E_{\rm in}$，后者可只读 $E_{\rm out}$，因为 $\partial B$ 整面保留。改动 $x$ 时 $E_{\rm out}$ 的任何读数逐格不变。故
$$
 \begin{aligned}
        \Delta_S&=Q_{S,n}(x',j,v)-Q_{S,n}(x,j,v)\in K,\\
        (\Delta_S)_C&=\sum_{C'\subset C\cap B^\circ}
           \left((Q_{E_{\rm in},n}')_{C'}-(Q_{E_{\rm in},n})_{C'}\right).
 \end{aligned}                                                     \tag{4}
$$
第一行因 $S\setminus U$ 也未改动。后行右边只读 $x,x',j,z$。这些结论按同一批点词上的粗细兼容使用，个别测试如发生错误，按 (3) 改权后仍为零极限。

现在在 $E$ 用另一份 (3)，两端取 $V$ 与 $Z$，共同层为 $D$。正距由 $B$ 的选择保证，不要求 $Z$ 离整个 $S\cap B$ 正距。补同一 $x'$ 核后，(4) 仍成立，但其左右两份读数在给定 $x,x',j$ 后条件独立。于是存在仅依赖 $x,x',j$ 的 $K$ 值函数 $d_n(x',x,j)$，使
$$
                    \Delta_S=d_n(x',x,j)                           \tag{5}
$$
以趋一概率成立。事实上两份条件独立的可数值变量落入同一 $K$ 元的概率，不超过第一份条件分布在 $K$ 中的最大原子。选此最大原子，按固定枚举打破并列，无质量时取零。回到 $T^E_n$ 并忘去 $Z$，(5) 在原先的重抽表上也成立。

## 选取同一原点

用 (3) 可在
$$
              T^J_n(dj)T^{V\cup J}_n(dv\mid j)
                               \prod_{i=0}^2 T^D_n(dx_i\mid j)
$$
中同时对任意两份 $x_i$ 用 (5)。因左边是差，故
$$
          d_n(x_2,x_1,j)=d_n(x_2,x_0,j)-d_n(x_1,x_0,j).
                                                                    \tag{6}
$$
各项取值紧，由 (5) 和 $Q_{S,n}$ 的紧性即可。可把 $x_0$ 固定为 $j$ 的可测函数，使 (6) 仍有趋一概率且 $d_n(x_1,x_0,j)$ 紧。说明选择方法。按 $T^D_n(dx_0\mid j)$ 用一个独立均匀数 $r$ 抽 $x_0(j,r)$。取递增穷竭 $K$ 的有限表 $K_h$，使
$$
            \limsup_n\Pr\{d_n(x_1,x_0,j)\notin K_h\}<2^{-3h}.
$$
对足够慢趋于无穷的 $N_n$，在原合成超滤下可令
$$
          \sum_{h\le N_n}2^h\Pr\{d_n(x_1,x_0,j)\notin K_h\}
                                                       \le 2.
$$
固定 $r$ 后此和的均值至多二，故可逐格取一份 $r_n$ 使该和至多八且 (6) 的失败概率至多原均值四倍。于是
$$
                \ell_n(x,j)=d_n(x,x_0(j,r_n),j)
$$
紧，且 (5) 给 (2)。在同一条件积中，给 $j,v$ 后两份独立 $x$ 的 $Q_{S,n}(x,j,v)-\ell_n(x,j)$ 以趋一概率相同。取最大条件原子为 $a_n(j,v)$，即有 (1)，$a_n$ 亦紧。用 (3) 回到原混合律并逐词限制即得所求。

## 条件满支撑

对每个固定 $\alpha$，在 (3) 右边限到 $Q_{S,n}=\alpha$ 再忘 $x$，所得律与 $M^{S\setminus U}_{\rho(\alpha),n}$ 等价。后者又与 $T^{S\setminus U}_n$ 限到粗号 $\rho(\alpha)$ 等价。因此给 $j,v$ 后取到 $\alpha$ 的概率，在这个粗号上紧离零。这里的概率按 $T^D_n(dx\mid j)$ 计算。由 (1)，给 $j,v$ 时 $Q_{S,n}$ 可按 $a_n(j,v)+\ell_n(x,j)$ 计算，条件错误概率依概率趋零；且 $\rho(a_n(j,v))=Q_{S\setminus U,n}$ 以趋一概率成立。

固定 $h\in K$，先把 $a_n$ 限在任意大有限名单。逐个固定 $a$ 在 $a_n=a$ 处用上一段的 $\alpha=a+h$，即得 $T^D_n(\ell_n=h\mid j)$ 在该处紧离零。有限求和，最后撤去 $a_n$ 的截断。这一概率只读 $j$，故在 $T^J_n$ 下也紧离零。给 $\ell_n$ 加一份紧的 $j$ 平移时同一结论可逐个有限平移使用。
