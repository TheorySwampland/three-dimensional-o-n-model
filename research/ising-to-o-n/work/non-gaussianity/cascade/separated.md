# 两枚未来点都未贴面时已须出现远处的大协方差

**研究推导，待复核。** 用[开关试验](switch.md)的 $N=3,4$、偶周期磁化率端点 $\beta_*$、$p=8$ 及同一份报告。本页加强[共同测量点](common.md)。两枚未读目标不能只靠彼此很近的协方差来承担该页的费用。调整计数还能把阈值从 $b^2v^{-2/3}$ 提高到任意接近 $b^2/v$ 的幂。对 XY 可用[同一试验](switch.md#两个相反方向的开关)的自由磁化率端点选择。

## 两枚目标均在前方

任取
$$
       0<\theta<1/2,\qquad
       0<\epsilon<\min(1/20,\theta/4,(1-2\theta)/4).
$$
设 $\sigma=\epsilon/4,\ a=\epsilon/100$，$0<\eta<10^{-8}\epsilon$。取 $1+\eta$ 的二荷纪录。每个二进法向档 $v$ 仍用[原浅点平滑](common.md#定义)，$A_j$ 为相应平移平均，$C^+_{jl}=\operatorname{Cov}_s(\overline A_j,\overline A_l)$。只考虑
$$
      D(j,v)\cap D(l,v)\ne\varnothing,\qquad
                         |j'-l'|_\infty>R v^\theta .
$$
对每一枚开关 $T$ 有下节给出的停时 $h_{jl}$，无穷或属于上述共同时间段。置
$$
       H_v=\frac1{n^2 b^2 v}
          \sum_{T}\sum_{j,l}
              \mathbb E_\nu\left[
                  C^+_{jl}(h_{jl})\mathbf1_{\{h_{jl}<\infty,\
                       C^+_{jl}(h_{jl})\ge b^2 v^{-1+\epsilon}\}}
                            \right].
$$
若 $D/\tau\to0,\ \tau\to0$，则对任意固定 $v_0>0$，
$$
       \boxed{\qquad
        \liminf\,\tau^4\sum_{v\le v_0} v^{-\epsilon} H_v>0 .
             \qquad}                                                \tag{1}
$$
右端的正下界与 $v_0$ 无关。尤其可只看 $vR\to\infty$ 的档，甚至要求 $vR>R^\beta$，$0<\beta<4/127$ 固定，此时 $\eta$ 还需按 $\beta$ 取得足够小。确实按[薄层振幅场 (5)](surface.md#两种加强)先取 $\beta<\beta'<4/127$，可在每个目标的必要费用中删去至 $R^{\beta'}$ 的距离，再删去所有 $vR\le R^\beta$ 的整档。

所以在必需的档中，两枚目标到当时活跃面的距离都在 $vR$ 到 $2vR$ 之间。若只要原始振幅协方差的检验，(1) 中的单项 $C^+_{jl}\mathbf1_{C^+_{jl}\ge H}$ 可换成构成它的原点对中 $C_{i r}\mathbf1_{C_{ir}\ge cH}$ 的绝对权之和，再付常数倍。因为平滑核的总绝对权有界，小于 $cH$ 的部分在过阈值时至多贡献一半。此时两点离活动面的法向距离仍都可取在 $[vR/2,3vR]$，其切向距离仍大于 $R v^\theta/2$。

## 删去每次过密的方格

记 $I_{jk}$ 为以下条件同时成立的指示。时间 $s\in D(j,v)$，$|j'-k'|_\infty>R v^\theta$，且
$$
 \begin{gathered}
       C_{jk}\ge b^2 v^{-1+a},\qquad
                |K_{T A_j k}|\ge b^2 v^{-1+a},\\
       \sup_{t\le s}\operatorname{Cov}_t(T,\overline A_j)
                                  \le b v^{-a}.
 \end{gathered}                                                      \tag{2}
$$
第一门槛含在[开关检验 (3)](switch.md#一份时钟)中。第二门槛以下的原始平方费用可以忽略。由 $|K_{T q_j k}|\le2 C_{jk}$，在 $|K_{T A_j k}|<b^2 v^{-1+a}$ 时，
$$
   |K_{T q_j k}|^2\le
      4 b^2 v^{-1+a} C_{jk}
           +4|K_{T q_j k}-K_{T A_j k}|^2 .
$$
故按初值薄层行和及[一次平滑](switch.md#深点换成一个开关)，该档费用除以 $Y$ 至多 $C\tau v^{a-2\eta}$。第三门槛允许直接删去某一小档曾超过它的全部目标，期望比例至多 $C\sum_{v\le v_0}v^a$，因为相应非负超鞅的初值至多 $C b$。

按 $z=v^\theta$ 取[未来方格](scatter.md#结论)。每一时刻对每个 $k$ 删去 $\sum_{j\in\mathcal J_b} I_{jk}$ 最大的 $L=\lceil z^{-1/3}\rceil$ 枚方格 $b$，同分时按固定顺序，得 $I'_{jk}\le I_{jk}$。这里 $\mathcal J_b$ 指切向落在该格内的全部目标。按该页的 (1)，所删平方费用的总均值为 $O(\tau Y)$。对剩余目标，由[时钟 (2)](switch.md#一份时钟)及 (2)，逐时有
$$
       \sum_j I'_{jk}\le N_k,\qquad
       \sup_j\sum_{l:\, |l'-j'|_\infty\le zR} I'_{lk}
                     \lesssim N_k/L,\qquad
                N_k=C n v^{2-a-3\eta}\omega_k^{-1/8},
                    \quad \omega_k=Y\lambda_k/\tau .
                                                                     \tag{3}
$$
确实删前总数也至多 $N_k$，删后每格至多 $N_k/L$，半径 $zR$ 的方块只碰到有界枚格。以下只在有速率时使用这两个数。

对每枚开关及前述切向相隔较远的点对，重取
$$
       h_{jl}=\inf\left\{t:
          \int_0^t\sum_k \omega_k^{3/4} I'_{jk}I'_{lk}\,ds
                                   \ge n v^{2+\sigma}\right\}.
$$
由 (3)，路径上达到停时的有序点对数至多
$$
                         C n^2 v^{2-\sigma-2a-6\eta}.              \tag{4}
$$
停时时两枚点的 (2) 末行仍成立，用到达前的连续性。

## 近点对的四阶量

按[共同测量的四阶和](common.md#在同一对浅点上拆成前后两段)取
$$
      J_v=\mathbb E\int\sum_{k,j,l}
               \omega_k^{7/8} I'_{jk} I'_{lk}
                                |\mathcal T(T,q_k;A_j,A_l)|\,ds .
$$
开关先固定。对单对，置 $m=b v^{-1-3\eta}$，$M=n b v^{1-\eta}$。有
$$
 \begin{aligned}
       |\mathcal T(T,q_k;A_j,A_l)|
           &\le C m^2 v^{-2\eta} c_{Tk}+|e_{jlk}|,\\
       \mathbb E\int_{D(j,v)\cap D(l,v)}\sum_k\lambda_k |e_{jlk}|^2 ds
           &\le C_\eta\tau v^\gamma m^4 v^{20}.
 \end{aligned}                                                      \tag{5}
$$
证明用两份独立后验，将四阶量写为 $\mathbb E_s[Z_{Tk} A_j^+ A_l^+]$。在 $x=A_j/(m v^{-\eta})$ 及副本 $x^*$ 上，将 $x+x^*$ 替换成光滑紧支且在 $[-1,1]$ 为恒等的 $\phi(x+x^*)$，将 $\widehat x$ 也作同样替换。另一枚点照做。有界部分直接用 $c_{Tk}$。误差按[单槽的 Fourier 分离](response.md#截断一枚未来点)展开。确实两枚浅点的两副本和都已在无序对上给出，乘上这些和的函数以后可把 $Z_{Tk}$ 换回 $\Delta T\,\Delta q_k/2$。逐项分离两副本，只多一份含 $A_l$ 或 $A_j$ 的同样因子。至少一项有某个单副本读数或其后验均值超过 $m v^{-\eta}/4$ 的限制。该项在每个预定阶上可取任意高次 $v$ 的小量，由[浅点高矩](response.md#两枚未来点)及 Doob 即得。将 $q_k$ 各自中心化，按[固定读数平方积分 (2)](response.md#一段内的平方积分)与 Hölder，得到 (5)。这一截断避免对 $c_{Tk}$ 只有 $O(b)$ 的均值使用逐点高阶插值。

对每对误差先用 Cauchy，因本段至多有 $C n v$ 个测量点，其带权绝对积分均值至多
$$
   C_\eta (n v Y/\tau)^{1/2}\sqrt{\tau v^\gamma}\,m^2 v^{10}
                                \lesssim C_\eta M m^2 v^9 .
$$
所有可能的点对数至多 $C n^2 v$。对 (5) 的主项，只在 $|j'-l'|_\infty\le zR$ 的部分用 (3)，再按 $\mathbb E\int\sum_k c_{Tk}\,ds\lesssim n b$，得到
$$
       J_v^{\rm near}\lesssim_\eta
           n^3 b^3 v^2\left(v^{\theta/3-2a-14\eta}+v^4\right).
                                                                    \tag{6}
$$
这一步只把两个未来点放在同一或相邻切向方格，未要求测量点也在附近。

## 远点对的共同停时

在 $J_v$ 的其余部分，按 $h_{jl}$ 拆开。用[两种稀疏积分](sparse.md#两种限制)。在 (1) 的计数假设把 $1/8$ 换成 $\sigma$，其证明中的噪声上界变为 $n b v^{1+\sigma/2}/\sqrt\tau$，插值再开根，把结论的 $v^{1/128}$ 换成 $v^{\sigma/16}$。在 (2) 把开关上界 $v^{-1/100}$ 换成 $v^{-a}$，所得概率项是 $v^{-a/2}\pi^{1/4}$。这两项的其余参数照用。

记 $H'_v$ 为去掉协方差阈值后的 $H_v$，则由 (4)
$$
           H'_v-H_v\lesssim v^{\epsilon-\sigma-2a-6\eta},
                    \qquad H'_v\lesssim v^{-2\eta}.
$$
后式用非负超鞅及先验薄层协方差总和。概率项对 $O(n^2 v)$ 个可能点对求和时，相对于点对数只付
$v^{(1-\sigma-2a-6\eta)/4-a/2}$，同样用 (4)。所以按[停时求和 (6)](common.md#在同一对浅点上拆成前后两段)，并入 (6)，
$$
       J_v\lesssim_\eta n^3 b^3 v^{2-46\eta}
                         \big(\tau^{-1/16}v^{\sigma/16}+\sqrt{H_v}\big).
$$
在[开关平方费用 (7)](common.md#回到磁创新)中也只须改为
$$
    \frac1Y\mathbb E\int\sum_{j,k}\lambda_k I'_{jk}|K_{Tq_jk}|^2 ds
      \lesssim_\eta \tau v^{-30\eta}
                     \left(\tau^{-1/32}v^{\sigma/32}+H_v^{1/4}\right).
$$
按 $v$ 求和，第一项消失，第二项至多是 (1) 左边括号内的四次根乘常数，由 $\epsilon/4>30\eta$。前述删除后，两开关合计仍有与充分小的 $v_0$ 无关的正下界，故 (1) 成立。
