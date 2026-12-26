# 冻结符号桥在任意长子段上的磁化下界

研究推导，待复核。把[访问高点](visit.md)中的两端距离换成实际走过的步数，允许取路中间的子段。用[逐边降温 (1)–(3)](../doubling/cooling.md)还能去掉对数损失，并在均值小的位置提高每步所需的代价。

## 结论

固定 $\beta>0$，在三维格盒内给定记录 $0<r_i\le1$。取自由符号图，$J_{ij}=\beta r_i r_j$，取零场二点 $G$。给定不同的 $x,y$，用下面两种 $x$ 到 $y$ 的桥之一。

* [高温子图的迹](visit.md#结论)按指定的边序行走。
* 整数流的每份边副本都单独计数，$x,y$ 各放一枚外腿，在每点给所有腿作均匀配对，取连接两外腿的那条路。各边的权为 $J_e^{n_e}/n_e!$，只要求加入外腿后逐点度数为偶。允许重访点，也允许用不同副本重复经过同一条边。

两者都记为 $\gamma$。另外在同张记录上用耦合 $(\beta+s)r_i r_j$、场 $h r_i$ 计算单位符号均值 $m_i$，$0<s,h\le1$。令
$$
   a_i=\frac h{h+m_i},\qquad
   w_{ij}=\left[\frac{-\log(1-m_i^2)-\log(1-m_j^2)}2
                       -\log(1+s/\beta)\right]_+ .
$$
对连续子段 $P$ 以 $|P|$ 计步数，每步都记一次两端。存在仅依赖于 $\beta$ 的 $c,C>0$，使
$$
  G(x,y)\,\mathbb E_{x,y}^r
       \exp\left(\sum_{ij\in\gamma}
                    (c\sqrt{a_i a_j}-w_{ij})\right)\le C .            \tag{1}
$$
更局部地，对固定 $u,v$ 和 $L\ge1$，令 $\mathcal B_{uv}(L)$ 为路中存在 $u$ 到 $v$ 的连续子段 $P$，满足 $|P|\ge L$ 且
$$
       \sum_{ij\in P} w_{ij} < \tfrac c2\sum_{ij\in P}\sqrt{a_i a_j}.
$$
可有 $u=v$。则
$$
         \boxed{\qquad
           \Pr_{x,y}^r(\mathcal B_{uv}(L))
                     \le \frac{C e^{-c' h L}}{G(u,v)} .
               \qquad}                                                \tag{2}
$$
分母只涉及该段的端点。

设 $\beta\in\mathcal D_N$、$m_*(\beta)=0$，$N\ge2$ 任意有限。在 $Q_{2R}$ 以真实逆温 $\beta$ 和任意确定外自旋抽记录 $r_i=|X\cdot s_i|$，再于同一盒内抽上述归一化的桥。存在 $\eta>0$，当
$$
                    L\ge C\big(h^{-1/\eta}+h^{-1}\log R\big)
$$
时，除去概率至多 $C e^{-c' h L}$，对所有端点在 $Q_R$、长度至少 $L$ 的连续子段，同时有
$$
  \boxed{\qquad
    \frac1{2|P|}\sum_{ij\in P}\!\left[(m_i^2-c_0^2s)_+
                                       +(m_j^2-c_0^2s)_+\right]
           \ge \frac{c' h}{h+\overline m_P},
       \qquad \overline m_P=\frac{\sum_{ij\in P}(m_i+m_j)}{2|P|}.
              \qquad}                                                \tag{3}
$$
常数可减小，$c_0>0$ 不依赖 $h,s,R$。特别是按两端计的 $m_i^2$ 平均至少为 $c' h^{2/3}$，且 $m_i>c_0\sqrt s$ 的访问比例至少为 $c' h$。高温子图的迹中每点最多计六次，故该类点的不同位置数至少为 $c' h |P|$。这里不对两点间的任意开路作断言。

## 统一的分段核

先记 $\rho_J(\gamma)$ 为以上两种路的未归一权，已除去各自的无源权和，故总和恰为 $G(x,y)$。两种路都满足以下性质。

* 若 $0<J'\le J$ 逐边成立，则
$$
       \rho_J(\gamma)\le
                \left(\prod_{e\in\gamma} J_e/J'_e\right)\rho_{J'}(\gamma).
                                                                        \tag{4}
$$
* 可以在指定的若干步处把路分段。每道分割取一枚有向步 $u\to v$，该步单独付 $J_{uv}$，前段止于 $u$，后段始于 $v$。前段求和至多付 $C_0 G(x,u)$，后段允许在任意逐边减弱的图上取上界。允许两段共用点，包括端点。重复 $k$ 道分割时，若每一步都可按时间顺序任选标记，所得和至多为
$$
 C_0^{k+1}\,G(x,u_1)J_{u_1v_1}G(v_1,u_2)\cdots
                        J_{u_kv_k}G(v_k,y)                             \tag{5}
$$
对相应标号求和。每段也可保留非负限制，在该段自己的减弱图上估计。

具体地，高温子图按[指定边序的迹权](visit.md#指定边序的迹权)取
$$
    \rho_J(\alpha)=
     \prod_{e\in\alpha}\tanh J_e\ \frac{Z_0(E\setminus B_\alpha)}{Z_0(E)} .
$$
对中间段允许在早先到达终点后继续走，仍依次只使用尚未走过的边。$B_\alpha$ 为行走时已经检查的所有边。对从 $i$ 到 $j$ 的这些可行段求和，每份奇点为 $i,j$ 的子图至多计七次。事实上从 $i$ 出发只按边序行走，允许在每次到达 $j$ 时停下，次数至多度数加一，$i=j$ 时也可取零步。这给出 $C_0=7$。在每一道分割后，未检查边上继续用同一规则，配分比连乘消去。单独拿出的步也可需检查若干闭边，其配分比至多一。由 Griffiths，每段的二点不超过原图的相应二点。这给出 (5)。同文的配分比单调性及 $\tanh J_e/\tanh J'_e\le J_e/J'_e$ 给出 (4)，允许中间段的上述继续规则。

对整数流用[删一条路的权 (2)–(3)](../disorder/obstacle.md#单份路径的权)，单点取 Ising，$\nu=1/2$。写 $n_i(\alpha)$ 为按序列计入首尾的访问数，零步算一次，$p_i^2$ 独立服从 $\operatorname{Beta}(1/2,n_i(\alpha))$，未访问时 $p_i=1$。记 $J^p_{uv}=p_u p_v J_{uv}$，$Z$ 为 Ising 配分。则
$$
     \rho_J(\alpha)=
       \frac{\prod_{e\in\alpha}J_e}
            {\prod_i(2n_i(\alpha)-1)!!}
                          \mathbb E_p\frac{Z(J^p)}{Z(J)} .
$$
配分比随 $J$ 逐边不增，故 (4) 成立。若 $\alpha$ 是到 $u$ 的前缀，另取 $uv$ 一步，后段 $\delta$ 从 $v$ 到 $y$，上式给整条路的权为
$$
   J_{uv}\frac{\prod_{e\in\alpha}J_e}
                 {\prod_i(2n_i(\alpha)-1)!!}
       \mathbb E_p\left[\frac{Z(J^p)}{Z(J)}\,p_v p_y
                                      \rho_{J^p}(\delta)\right] .
$$
这是把前段配对全部抽走，在余图留下 $v,y$ 两枚外腿，故有相应的两个缩小因子。也可用 Beta 矩逐点检查，后段在每点连外腿在内正好给 $p_i^{2n_i(\delta)}$。丢掉 $p_v p_y\le1$ 后即得分割规则，此处 $C_0=1$。

## 插入沿路的步权

令 $\widetilde J_e=J_e e^{-w_e}$，其零场二点为 $\widetilde G$。由[逐边降温的行和界](../doubling/cooling.md#三维冻结记录)，
$$
                    \sum_j\widetilde G(i,j)\le C/a_i.
$$
记 $D=\operatorname{diag}(\sqrt{a_i})$。$D\widetilde G D$ 在正向量 $(1/\sqrt{a_i})_i$ 上逐项至多为该向量的 $C$ 倍，所以其算子范数至多 $C$。令 $B=D\widetilde J D$，则
$$
       \|\widetilde G^{1/2}B\widetilde G^{1/2}\|_{\rm op}
                \le \|\widetilde J\|_{\rm op}\|D\widetilde G D\|_{\rm op}
                \le C .
$$
这里把 $\widetilde J$ 视为对称邻接矩阵，度数至多六。

在 $\widetilde J$ 或任意更弱的图上，对每条路插入
$\prod_{ij\in\gamma}(1+\lambda\sqrt{a_i a_j})$，展开后在每个被选中的步上用 (5)。由逐项比较，选中 $k$ 步的总和至多
$$
        C_0^{k+1}\lambda^k
          [\widetilde G(B\widetilde G)^k]_{xy}\le C_0(C\lambda)^k .
$$
末步用两端 $\widetilde G$ 的对角为一。取固定小 $\lambda>0$ 再求和，得到插入
$\exp(c\sum_{ij\in\gamma}\sqrt{a_i a_j})$ 后总权仍至多 $C$，高温图允许中间段的继续规则。结合 (4) 得 (1)。

对任一 $K\le J$，将其降至 $K_e e^{-w_e}\le\widetilde J_e$，同理在 $K$ 上仍有该指数估计，$w,a$ 始终取原来的两张表。因为 $\sqrt{a_i a_j}\ge h/2$，所有坏段从 $u$ 至 $v$ 的权和至多 $C e^{-c'hL}$，这一点在任意减弱图上一致。

## 两端的代价只依赖截取的区间

在一条坏段之前及之后各单拿出相邻一步，没有该步时以端点重合作代替。用分割规则，全部有这样的段的原路权至多
$$
 C e^{-c'hL}
    \left(\mathbf1_{x=u}+\sum_{z\sim u}G(x,z)J_{zu}\right)
    \left(\mathbf1_{y=v}+\sum_{z\sim v}G(y,z)J_{zv}\right).
$$
这是按所有可能的坏段位置求和，允许一条路重复计入。由 Griffiths，
$G(x,u)\ge G(x,z)G(z,u)\ge G(x,z)\tanh J_{zu}$，故两括号至多为 $C G(x,u)$ 和 $C G(v,y)$。再用
$G(x,y)\ge G(x,u)G(u,v)G(v,y)$，除以 $G(x,y)$ 即得 (2)。

最后用[任意外界的幂次逆矩](determinant.md#无磁化发散点)，可取常数 $0<\eta<1$ 及固定 $0<p<1$，使对 $u,v\in Q_R$，
$$
      \log\mathbb E^\tau [G(u,v)^{-p}]
               \le C(1+|u-v|_\infty)^{1-\eta}.
$$
确实当距离至多 $R/2$，可先在 $u$ 周围用两倍距离的盒，按 DLR 给定其外界，再用 Griffiths 增图。小的固定距离可用最短路及单点密度，也可取固定大盒。距离大于 $R/2$ 就用整体盒。坏段还要求长度至少 $|u-v|_\infty$，故将 (2) 的右边以 $L\vee|u-v|_\infty$ 代入后取 $p$ 次幂，再对记录平均，所付正项可由 $L\ge C h^{-1/\eta}$ 吸收。对至多 $C R^6$ 个端点对取并，用 $hL\ge C\log R$ 吸收，即得所述失败率。整个界对抽桥前根据记录选择 $x,y$ 亦有效。

在成功事件上用[降温费用 (3)](../doubling/cooling.md#三维冻结记录)上估 $w$，下估则用
$\sqrt{a_i a_j}\ge h/(h+(m_i+m_j)/2)$ 及 Jensen，得 (3)。记沿段两端的 $m_i^2$ 平均为 $B$，则 $B(h+\sqrt B)\ge c h$，给出所述 $h^{2/3}$。$m_i\le1$ 给出访问比例。

## 同一条桥上的多种场强

固定 $s\in(0,1]$，取 $0<\delta<\eta$。记
$$
   H_i=\inf\{h>0:m_i^r(\beta+s,h)>c_0\sqrt s\},\qquad
   \chi_i=\sum_j G_{\beta+s}^r(i,j)r_j .
$$
若 $R$ 充分大，除去至多 $C e^{-cR^{1-\delta}}$ 的概率，所有端点在 $Q_R$、长度至少 $R$ 的子段有
$$
  \frac1{2|P|}\sum_{ij\in P}
       \big[\min(R^\delta,1/H_i)+\min(R^\delta,1/H_j)\big]
                                              \ge c_\delta\log R .     \tag{6}
$$
事实上对 $R^{-\delta}\le h\le1$ 的所有二次幂同时用 (3)。每档 $H_i\le h$ 的比例至少是 $c h$，除以 $h$ 再相加，逐点费用至多是相应截断量的两倍。按零场 Ising 的 GHS 或第一次切到场腿，$m_i^r(\beta+s,h)\le h\chi_i$，故 (6) 也给出沿桥 $\min(R^\delta,\chi_i)$ 的平均至少为 $c_\delta\sqrt s\log R$。此处是沿路的平均，尚未把它换成任意预定位置的平均。
