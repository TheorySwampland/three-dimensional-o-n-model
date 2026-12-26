# 正密度母尺度上的精确二荷转移

**研究推导，待复核。** 取三维最近邻零场自由 XY，$\beta_\chi$。将[稀疏偶极背景](../stress/background.md)和[两枚同号腿的整层插入](../stress/chain.md)中的全格距条件去掉，改用[正下密度集 $\mathcal A$](../recurrent/power.md#选择及记号)。方法是对两团各带一枚反号腿的量使用两个**局部**偶极作分母，远处只需可和的上界。真空初值由[差荷行列式](determinant.md)和[任意方向荷比](direction.md)给出。

## 结论

沿用[荷比](direction.md)的 $G,g,K,u,b,B,U,Q$，取
$\max(3/2,3-\eta_0)<\rho<3$，$\eta_0>0$ 如母尺度选择。定义
$$
                d_t=b_t/u_t,\qquad \lambda=d_R/d_s .
$$
令 $R=2^j,\ j\in\mathcal A$，取 $L\asymp R$。内半径 $s$ 只须是二进数、$s\le L/8$ 且满足二荷近纪录 $B_s\le C_* b_s$。则对任意 $x,x'\in[-s,s]^3$，
$$
      \boxed{\qquad
          \|B_L(z_x z_{x'})\|\lesssim u_R\,\lambda = b_R/d_s .
             \qquad}                                                 \tag{1}
$$
$B_L(F)$ 是[两端留白到时刻 $\pm L$ 的真整面转移](exterior.md#结论)，与标量上包络 $B_s$ 区分。特别取 $s=1$、$x=x'=0$，
$$
                 \|A^L z_0^2 A^L\|\asymp b_R ,
$$
其中 $A$ 为一步转移。下界只用真空向量，其像的范数为 $b_{2L}$。

下列比较在全文中使用。$R$ 的固定倍率上 $G\asymp u_R,\ \sqrt K\asymp P\asymp b_R$，$P$ 是普通单端的一访。对 $s$ 同理。这是[合格壳比较 (3)](../../embedding/association/residence-power.md#结论)及[母尺度合格性](../recurrent/power.md#在含许多非高斯纪录的区间内支付)。因而 $Q_R\asymp d_R,\ Q_s\asymp d_s$。在 $s\le R$ 时，
$$
        c\,s/R\le\lambda\le C (s/R)^\alpha,\qquad
        \frac{u_t}{u_R}\lesssim(t/R)^{-1-\eta}\quad(t\ge R),
             \qquad \alpha,\eta>0 .                                 \tag{2}
$$
第一项下界用[两端一访比较 (3)](../../non-gaussianity/ratio/arm.md#两种端点)，该式不用高斯性。上界用[平滑荷比 (5)](../recurrent/power.md#在含许多非高斯纪录的区间内支付)。第二项用[向两边计数 (1)](../../non-gaussianity/selection/anchor.md#同一批非高斯半径向内向外都有幂次比较)。$s$ 与 $R$ 同阶时用普通 Wick 行和已经足够，以下只处理 $s/R$ 充分小。

## 两根正腿带一个近负端

取固定小比例 $r=\lfloor c_0L\rfloor$，令 $a=u_R,\ A_0=g_r$，故 $a/A_0$ 可随 $c_0$ 取小，使用[轴向尺度比较](../../continuity/prediction.md#逐点的尺度比较)。以下 $s\ll r$。写
$$
             P_*=x+x',\qquad T=P_*-v,\qquad v=x+r e_1 ,
$$
$e_1$ 是空间轴。令 $\vartheta$ 是垂直时间轴的整面或半整面反射，$D=|\vartheta x-x|\ge L$，则有
$$
                C(T-\vartheta T)
                       \lesssim \lambda^2 A_0^2 g_{\lfloor D/8\rfloor}.
                                                                         \tag{3}
$$
要点是右边保留可求和的轴值，即便 $g_D$ 远小于同尺度的盒平均也可用。

置 $h=1+\log(g_{\lfloor D/8\rfloor}/g_{8D})$。轴向对数凸性给
$h^m g_{\lfloor D/2\rfloor}\lesssim_m g_{\lfloor D/8\rfloor}$ 对任意固定 $m$ 成立，因为在前一段的对数损失占全损失的固定正比例。若 $\lambda h^{2\rho}\ge c_1$，普通 Wick 上界 $C A_0^2 g_{\lfloor D/2\rfloor}$ 立即给出 (3)。以下设 $\lambda h^{2\rho}<c_1$，其中 $c_1$ 充分小。由 (2)，$s\lesssim\lambda D$。在位移 $\vartheta x-x$ 的 $100s$ 邻域内一致有
$$
              G\asymp g_D,\qquad
              P+\sqrt K\lesssim d_R h^{2\rho}g_D .                   \tag{4}
$$
前者用[相对梯度的窗口 (3)](../../large-charge/directionalratio.md#结论)，窗口半径至少 $c D/h^2$。后者用[宽指数比较 (1)](direction.md#比较式)，该邻域内所用 $h_t$ 均至多 $h$，$Q_t\lesssim Q_R$。

在[裂腿单段 (4)](../pole/split.md#二荷纪录处的一段)取宽度 $2s$，先对 $P_*$ 再对 $\vartheta P_*$ 使用，得
$$
                C(P_*-\vartheta P_*)\lesssim
                          \lambda^2 h^{4\rho} g_D^2 .
$$
确实每次远端的 $P/G$ 至多为 $C c_1 d_s$，满足单段条件，且每次支付 $C/d_s$，最后剩下的 $K$ 用 (4)。把远端换成 $v,\vartheta x$，由同式只裂一次，得
$$
                C(P_*-v-\vartheta x)
                             \lesssim \lambda h^{2\rho} A_0 g_D .
$$
此时可取 $\vartheta x$ 为第一远端，另一个端 $v$ 不需单段的小量要求。剩下的两同点同号腿三点用[一访三角 (2)](../drift/cone.md#小锥和两端)，即每项至多为 $C d_R h^{2\rho} A_0 g_D$，近位移用 $r$ 的固定倍比较。

现在用[差荷行列式 (2)](determinant.md#同侧磁词的面积平方)，单腿取共同的 $x$，所以和号只剩 $x'$ 一项，
$$
 \begin{aligned}
    g_D\, C(T-\vartheta T)
       &\le C(P_*-v-\vartheta x)^2\\
       &\quad+C(x-v-\vartheta x+\vartheta v)
                    C(P_*-\vartheta P_*)\\
       &\lesssim \lambda^2 h^{4\rho} A_0^2 g_D^2 .
 \end{aligned}
$$
其中中性词用普通 Wick。除以 $g_D$ 即得 (3)。

## 长链的单近对

把各块放在间距 $2L$ 的时间链上，每个块 $i$ 有上述一对 $P_i=x_i+x_i'$ 及一枚横移 $r$ 的辅助点 $v_i$。允许时间反射。记
$$
 h_{ij}=a|i-j|^{-1-\eta}\quad(i\ne j),\qquad h_{ii}=A_0.
$$
这里 $h_{ij}$ 是块核，不再是 (4) 的对数因子。异块二点至多 $C h_{ij}$，且
$$
          \sum_{j\ne i} h_{ij}\lesssim a,\qquad
          \sum_{k\notin\{i,j\}} h_{ik}h_{kj}\lesssim a h_{ij}.
$$
设 $W$ 是在任意有限组块上每块一枚短偶极 $\pm(x_i-v_i)$，记 $C_W(P)=C(W+P)/C(W)$。对未放偶极的块 $i,j$，由[普通腿估计 (3)](../stress/background.md#背景的分母与普通腿)的同一归纳，有
$$
 \begin{aligned}
  \tfrac12 A_0\le C_W(\pm(x_i-v_i))&\le2 A_0,\\
          C_W(p_i-q_j)&\lesssim h_{ij}\qquad(i\ne j).
 \end{aligned}                                                       \tag{5}
$$
这里 $p_i,q_j$ 为相应块上的任一使用位置。具体地，新增正腿若与已有偶极的负腿相配，余项付 $C_1\sum h_{ik}h_{kj}/A_0$。先定 $C_1$ 再取 $a/A_0$ 小可关上异块上界。新增整枚偶极时该余项至多 $C C_1 a^2/A_0$，反向损失由 Ginibre 的两种方向和控制。故 (5) 不用任何异块二点下界。

若 $i,k,l$ 均未放偶极，$q_k,q_l$ 位于各自的块内，在第 $i$ 块时须为 $v_i$，则
$$
              C_W(P_i-q_k-q_l)\lesssim
                            \lambda h_{ik}h_{il}.                    \tag{6}
$$

先令 $W$ 空。若 $k=i$，取 $v_i$ 为裂腿单段的第一远端，因 $d_R/d_s$ 可取小。两枚同点腿的三点由[一般远近的一访比较 (1)](../../embedding/association/residence-power.md#结论)至多为 $C b_R h_{il}$，其中近位移与 $r$ 同阶，二荷上包络可用 $C b_R$，常数允许依赖已定的 $c_0$。除以 $d_s$ 即够。若 $k,l$ 均异于 $i$，用[短段三角 (3)](../pole/split.md#裂腿三角和短段)在负端插入 $v_i$，
$$
   A_0 C(P_i-q_k-q_l)
     \le G(x_i-q_k) C(P_i-v_i-q_l)+G(x_i-q_l) C(P_i-v_i-q_k).
$$
得真空式。一般 $W$ 时从真空抽取 $P_i$ 和它们的两名负伙伴。如[带一枚近对 (4)](../stress/background.md#带一枚和两枚近对的比值)，每打开一枚背景偶极至多增加一段 $\sum_{t\notin\{i,k\}} h_{it}h_{tk}/A_0\lesssim h_{ik}$，至多打开两枚。余普通腿用 (5) 及[背景 Wick (1)](../stress/background.md#目的和规模)，得 (6)。

## 只除以两枚局部偶极

取 $i\ne j$，$T_i=P_i-v_i$，$T_j=P_j-v_j$，且 $W$ 不含 $i,j$。置
$$
                 V=x_i-v_i+v_j-x_j,\qquad
                 S=T_i-T_j=V+x_i'-x_j'.
$$
有
$$
                       C_W(S)\lesssim\lambda^2 A_0^2 h_{ij}.         \tag{7}
$$
在 $W$ 为空时，取两团之间的时间反射面，两端反射位移均与 $|i-j|L$ 同阶且至少为 $L$。反射 Cauchy 及 (3) 即给出结论。

加入一枚 $p_t-q_t=\pm(x_t-v_t)$ 得背景 $W'$。以 $W+V$ 为共同标签，从差方向的 $p_t$ 交换，得
$$
 \frac{C_{W'}(S)}{C_{W'}(V)}-\frac{C_W(S)}{C_W(V)}
 \le
 \frac{C_W(V+x_i'-q_t)\,C_W(V+p_t-x_j')}
      {C_W(V)\,C_W(V+p_t-q_t)} .
$$
分母由 (5) 至少是 $c A_0^5$。第一个分子因子将 $v_j-x_j$ 放进背景，用 (6) 于 $P_i-v_i-q_t$，至多 $C\lambda A_0^2 h_{it}$。第二个因子同理至多 $C\lambda A_0^2 h_{tj}$。故增量求和至多 $C\lambda^2 a h_{ij}/A_0$。乘回 $C_W(V)\asymp A_0^2$，得 (7)。这个分母的两条边都在各自的块内。

## 取整面算子范数

给每块指定符号 $\epsilon_i=\pm1$，现在取全背景
$W=\sum_i\epsilon_i(x_i-v_i)$，每块补入
$\epsilon_i(x_i'+v_i)$ 两枚腿。赋权 $w(x_i')=\lambda,\ w(v_i)=1/A_0$。对补入的任意一正一负腿 $p,q$，必在异块 $i,j$，有
$$
                         C_W(p-q)\lesssim h_{ij} w(p)w(q).
$$
先从 $W$ 去掉这两块的偶极。两端都是原位置时用 (7)，只有一端是原位置时另一端的辅助腿同点消去，用 (6)，均为辅助腿时用 (5)。再除回两枚偶极的费用 $\gtrsim A_0^2$ 即得。

对全体补腿用背景 Wick。提取全部权，余下每配一条边只付 $C a$ 的行和，再乘 $C(W)\le(2A_0)^n$，故对 $n$ 个块
$$
                  C\Big(\sum_i\epsilon_i P_i\Big)
                                    \le (C a\lambda)^n .             \tag{8}
$$
允许链两端的时间面各有固定个数的额外普通标签，与最近块中心间隔 $L$。如[整层取根](../stress/chain.md#从时间链取根)，遇端点先付其配对。与补腿相接时 (5)、(6) 的证明只需端点的时间间隔下界，端点互配可用同块普通腿上盖 $1+C a^2/A_0$，由 (5) 的同一归纳。故 (8) 右端只多出依赖端点、$L,s$ 的常数及 $n$ 的固定次幂。

取 $n$ 偶，交替放置 $F=z_x z_{x'}$ 和其时间反射共轭。用两端的任意固定整面三角多项式 $f,\bar f$ 测试，得到
$\langle f,(B_L(F)^* B_L(F))^{n/2} f\rangle$ 的上界。取 $n$ 次根送无穷，再用三角多项式稠密和谱定理，即得 (1)。若 $s/R$ 有固定正下界，省去所有背景，直接用同号两腿必跨出及 $C a$ 的行和即可。常数不依赖所选的两枚格点，允许同点。
