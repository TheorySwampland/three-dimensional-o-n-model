# 沿角桥观察起点响应的对数下降

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取[周期热力学极限](../../continuity/sphere.md)。从[起点至终窗的角桥](../newton/filter.md#从初点向体窗读)保留当前位置的响应分母。其按距离分档的界没有随盒径增长的任意小幂因子，故在二荷平方可和时可处理固定小距离。

置
$$
    X_R=\sum_{j\in Q_R}\langle z_0\bar z_j\rangle,\qquad
    A=\sqrt{X_R/R^3},\qquad
    B_D=\max_{1\le l\le D}(l/D)^2 b_l,\qquad
    b_l^2=\langle z_0^2\bar z_{le_1}^2\rangle,\quad z=s^1+\mathrm i s^2 .
$$
取起点 $y=0$，终窗 $F=\mathbf1_{Q_R}/(R^3 A)$。在初始第一平面平方振幅 $a$ 的原边缘上加一条 $y\to F$ 的**未归一**角桥 $\mu^a_{yF}$，合计后按总质量归一，记所得概率为 $\mathbb P$。总质量在热力学极限中为 $A$。固定 $a$ 下的二点 $G_a$ 含实际半径。沿桥以 $s$ 记实际时间、$\tau$ 为终时，$I_s$ 为位置，$r=a-T_{[0,s)}$ 为当前平方振幅。令
$$
     m_s=G_r(y,F),\qquad h_s=G_r(I_s,F),\qquad
     D_s=1\vee|I_s-y|_\infty,\qquad
     L_s=\log(m_0/m_s).
$$
$L_s$ 连续不减。下文固定 $R$ 后的桥上界均按热力学上极限理解。

## 位置分辨的费用

对任意固定 $C>1$、$k\in Q_{CR}$ 和 $D=1\vee|k-y|_\infty$，有
$$
  \boxed{\begin{aligned}
    \mathbb E\int_{I_s=k}\frac{m_s}{h_s}\,dL_s
                         &\lesssim_C B_D^2 ,\\
    \mathbb E\int_{I_s=k} dL_s
                         &\lesssim_C B_D .
  \end{aligned}}                                                    \tag{1}
$$
特别地，若
$$
                        p=\limsup_l \log_l(l^3 b_l)<3/2 ,
$$
则对每个 $\eta<3-2p$，
$$
       \mathbb E\int_{D_s\le CR} D_s^\eta
                         \frac{m_s}{h_s}\,dL_s \lesssim_{C,\eta}1 .
                                                                    \tag{2}
$$
这是因为 $B_D\lesssim_\beta D^{-\beta}$ 对任意 $0<\beta<3-p$ 成立，且可取 $2\beta>3+\eta$。

为证第一行，按[角图导数 (3)](../continuation/budget/slow.md#固定终点和一根活动腿)，在 $I_s=k$ 写
$$
 t=r_k,\quad g=G_r(k,y),\quad
 J=\langle z_k^2\bar z_y\bar z_F\rangle_{2,r},
 \qquad
       0\le-\dot m_s\lesssim
         \mathbf1_{\{k=y\}}h_s/t+F_k g/t+J/t^2 .                   \tag{3}
$$
在真实切口以 $\mu_{yk}$ 表物理普通桥的前段测度，$\rho_q$ 为扣完前段后球面图的平面振幅律。用[同一前段的两种读法](../traceaxis/color.md#一份公共的底层测度)换元为 $d\Lambda=d\mu_{yk}\,d\rho_q(r)$。未归一的当前时间积分须乘续臂质量 $h_s$，与 $m_s\,dL_s/h_s=-dm_s/h_s$ 中的分母恰好抵消。因此只要求 (3) 右端关于 $\Lambda$ 的积分。按[活动点的逆幂](../continuation/budget/response.md#消去任意固定次数的逆端点因子)，$g/t,\ h_s/t,\ J/t^2$ 在这种积分中都可去分母。拼接前段，$g$ 的积分至多 $C B_D^2$，$k=y$ 时 $h_s$ 的积分至多 $C A$。

这里需要 $J$ 的积分有**一致常数**。拼回去并放开配法，上界为
$$
                   C\langle z_k^3\bar z_y^2\bar z_F\rangle .
$$
以 $W$ 覆盖 $F$，取半径 $(C+2)R$ 的较大均匀窗，逐点高度 $1/(R^3 A)$。有 $G(k,W)\asymp A$，且[一内窗一真腿 (4)](../replica/collar.md#不在内尺度要求纪录)给
$\langle z_k^2\bar z_y\bar z_W\rangle\lesssim_C A B_D$。此处只用该文的内窗估计，包络取幂二，不要求 $R$ 为二荷纪录。于是[钉点同号源 (2)](../reconnect/pin.md#钉点后的同号源)在 $k$ 保留一根共同的 $W$，给出
$$
       \langle z_k^3\bar z_y^2\bar z_F\rangle
           \lesssim
          \frac{\langle z_k^2\bar z_y\bar z_W\rangle^2}{G(k,W)}
                               \lesssim_C A B_D^2 .
$$
$k=y$ 时也可以用 $|z_y|\le1$ 和平面角矩非负。$F_k\lesssim A$，合并各项，除去总质量即得 (1) 首行。

次行在 $k\ne y$ 时用 $J\le C g h_s$，由[四标签比较](../../large-charge/labelexchange.md#三角不等式)即得。又 $g h_s\le t m_s$，见[同图角核 (2)](height.md#同一前缀只计一次每层的首次访问)，$F_k g\le m_s$。于是 (3) 给 $\dot L_s\le C/t$。在 $k=y$ 时 $J=t m_s,\ h_s=m_s$，同样成立。给定 $a$，在 $k$ 的全部时间比例 $T_k/a_k$，若有访问则服从 $\mathrm{Beta}(1,1)$，见[真实时间在钉点的分配 (4)](../reconnect/pin.md#真实时间在钉点的分配)。因此 $\int_{I_s=k}ds/r_k=-\log(1-T_k/a_k)$ 的均值恰是访问概率。未归一的访问质量是 $2\int T_k\,d\mu^a_{yF}/a_k$，由切口恒等于
$\langle z_k^2\bar z_y\bar z_F\rangle_{2,a}/a_k$。去掉 $a_k$ 分母后平均回原球面图至多 $C A B_D$。具体地，固定其它振幅，顶点 $k$ 的振幅与先验 Beta 密度只相差单颗星的有界配分比；在该单点把分子角图的非负幂级数除以 $a_k$ 仍有非负系数。因此可先把该点振幅限在 $[1/2,1]$ 只损常倍，再放开并用与首行相同的一内窗一真腿估计。由此证毕。

## 起点在末图上的损失

若 $p<3/2$ 而 $x=\limsup_R\log_R X_R>p$，取 $X_R=R^{x+o(1)}$ 的一列。任取
$$
    0<\eta<3-2p,\qquad 0<\xi<1/p,\qquad
      0<\epsilon<1,\qquad 0<c_1<x-p .
$$
在整路留在 $Q_{CR}$ 的事件上，除去 $\mathbb P$ 概率趋零的例外，有
$$
 \boxed{\quad
    \int_0^\tau
       \mathbf1_{\{D_s>(\log R)^\xi,\quad
                     h_s/m_s>D_s^\eta(\log R)^{1-\epsilon}\}}
                        \,dL_s\ge c_1\log R .
        \quad}                                                     \tag{4}
$$
固定 $C$ 充分大时留盒事件有一致概率正底；由[六面反射截断](../newton/filter.md#在上指数二的一列上)，出盒的未归一质量至多 $C' g_{\lfloor C R/2\rfloor}/A\lesssim A/C$，只用[尺度比较](../../continuity/prediction.md#逐点的尺度比较)及 $g_R\lesssim A^2$，不依赖 $x=2$。

事实上在桥的概率下，$\mathbb P\{m_0\le a A\}\le a$ 于热力学上极限，因为给定初始振幅的质量就是 $m_0$。另一方面
$$
       \mathbb E m_\tau\lesssim
               \langle z_y^2\bar z_F^2\rangle/A
                      \lesssim B_R/A .
$$
这是在末图续读同一对端点的另一条桥，再按[同表两块卷积](../traceaxis/color.md#一份公共的底层测度)回到原物理表。因 $B_R/A^2\le R^{p-x+o(1)}$，任取 $c_1<c_2<x-p$，先选充分小的固定正数 $\alpha$ 使 $c_2+2\alpha<x-p$，取 $a=R^{-\alpha}$ 并作 Markov，即有 $L_\tau\ge c_2\log R$ 的概率趋于一。

在 $D_s\le(\log R)^\xi$ 上用 (1) 次行，对 $k$ 求和只付 $C(\log R)^{\xi p'}$，其中 $p'>p$ 足够接近 $p$，$\xi p'<1$。在 $D_s\le CR$ 且 $h_s/m_s\le D_s^\eta(\log R)^{1-\epsilon}$ 上用 (2)，对数下降的期望至多 $C_{C,\eta}(\log R)^{1-\epsilon}$。两部分除以 $\log R$ 均依概率趋零，得到 (4)。

因此在上述反设下，起点响应的损失不能只在有界近邻完成，且就对数下降的大部分而言，活动点响应和原点的**当前**响应相差至少一个可发散的倍率。两个响应共用同一张扣过真实前缀的角表。这里未把 $m_s$ 替换为初始响应 $m_0$，也未排除 $m_s$ 本身已经变小而造成的这一比值。
