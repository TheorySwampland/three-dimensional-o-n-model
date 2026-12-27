# 向外的一维作用与被动正壁有限矩

研究推导，待复核。沿[峰值与两端条件 (T)](anchor.md#内端序列)，只用 (T) 的正向。$N=N_i$ 为格步数，分量数仍取三或四。以下给[外端参考窗](../scalar/orbit.md#靠外端固定一次参考窗)、[有号方向消去](../scalar/line.md)、[归一化作用](../scalar/remote.md)在真实模型的版本。所有原格上确界均显式预留多项式余量。

## 一份固定的外端参考

可取整数 $J_i\to\infty$，$2^{J_i}\le N$，使每当 $k_i\to\infty,\ k_i\le J_i$，在 $2^{k_i}N$ 尺度的磁聚点均为共形。因为可先对 $0\le k\le J_i$ 要求 $Y_{2^kN}$ 与 $S_{k\log2}P_*$ 距离一致趋零，这只需令 $J_i$ 走得充分慢，然后用 (T)。记 $R_k=2^k N$。存在固定大二幂 $L$，取[正窗](anchor.md#先固定一对正窗再放大观测半径)在 $LN$ 尺度的读数为 $U_i$。令 $k_0=1+\log_2 L$，$D_k=\|\Pi_{R_k}U_i\|_2$。对 $k_0\le l\le k\le J_i$，有
$$
        D_k\ge c_L 2^{-\rho_0 k},\qquad
        D_l\le C_L 2^{\rho_0(k-l)}D_k.                              \tag{1}
$$
而当 $k\to\infty,\ k\le J_i$，在 $Y_{R_k}\to\Phi\in\mathcal F$ 的任一列，$U_i/D_k$ 的各固定比例球外预测强二阶收敛到该场单位首标量的相应球面代表。特别
$$
          D_{k+m}/D_k\longrightarrow2^{-m d(\Phi)}
                                      \qquad(m\text{ 固定整数}).      \tag{2}
$$
若 $k+m$ 超出上述档，仍以其实际球外范数定义。

证明从 $n=L N$ 起以相对档 $h=k-\log_2L\ge1$ 计。考察
$$
                     B_h=2^{\rho_0 h}D_{\log_2 L+h}.
$$
若令 $L\to\infty$ 且 $i$ 充分大，则每个所用起始尺度的磁聚点都是共形。对每个固定 $h$，由[正窗首层下界 (2)](anchor.md#先固定一对正窗再放大观测半径)，$\liminf B_h\ge c2^{(\rho_0-d_*)h}$。同一极限下 $\max_{l\le h} B_l/B_h$ 有不读 $h$ 的常数上界。确实在一份共形聚点，中心化正窗在单位球的预测二阶有一致上界，内部不变且去真空，故半径 $2^l$ 处至多 $C2^{-ld(\Phi)}$，由首层下界除回即可。

若对任意充分大固定 $L$ 都无法在一切充分大 $i$ 及全部所用 $h$ 上保持 $B_h\ge c/2,\ \max_{l\le h} B_l/B_h\le C'$，其中取 $C'$ 比刚才的上界及一都大，则可取 $L\to\infty$ 的失败列。失败档 $h$ 必趋于无穷，且此前含当档的最大值趋无穷。取达到最大值的最后一档 $h'$，由统一二阶上盖 $h'\to\infty$。此处满足[定号 (3)](crest.md#原格记录)的历史条件，起始单位和此前各档均受控，所遇磁聚点仍共形。故 $B_{h'+1}/B_{h'}$ 的任何极限都至少为 $2^{\rho_0-d_*}>1$。必有 $h'=h$，与失败矛盾。固定一次这样的 $L$，得到 (1)，再在全部 $k\to\infty$ 的所用档以 (1) 检验历史即给 (2) 及首标量收敛。


## 有号剩余方向的一致衰减

给定常数 $S\ge1,D>0$。令 $V$ 是支在 $Q_{SN}$ 的实活动读数，中心化、内部 $O(2)$ 不变。在半径 $128(S+1)N$ 的被动正壁参考 $\nu^+$ 下要求
$$
       \|V\|_\infty\le N^D,\qquad
       \|\nabla^\gamma V\|_{L^M(\nu^+)}
                        \le C_\gamma N^{-|\gamma|}
                             \qquad (|\gamma|\le k_1).
$$
$M,k_1$ 充分大但固定。若改用其它固定大倍数参考，只须在应用[有向密度](../passage/cut.md#共同参考的两种用法)时留足比例余量。取 $k_*$ 固定，$2^{k_*}\ge 1000(S+L+1)$。对 $k_*\le k\le J_i$，令
$$
   c_k=\frac{E[(\Pi_{R_k}V)(\Pi_{R_k}U_i)]}{D_k^2},\qquad
      b_k=\frac{\|\Pi_{R_k}(V-c_k U_i)\|_2}{D_k}.
$$
则存在 $\xi>0$ 使
$$
          |c_k|\lesssim_S 1,\qquad b_k\lesssim_S 2^{-\xi k}.        \tag{3}
$$
常数另可依赖 $D$ 和起始界。取 $\xi$ 小于[其他内部单态与首层的统一间隙 (1)](hull.md#结论)，并使 $\rho_0+\xi<3$。固定 $M,k_1$ 使[有限矩传递 (3)](../relay/power.md#结论)在此幂下能给三阶预测矩即可。

事实上起始 $b_{k_*},c_{k_*}$ 有界，因全格局部活动律以 $\nu^+$ 的固定倍数上盖，且 $D_{k_*}$ 有固定正底。嵌套给 $|c_{l+1}-c_l|\lesssim b_l$。反设在 $k\le J_i$ 中有 $2^{\xi k} b_k$ 趋于无穷，取此前最大的一档仍记 $k$。则 $k\to\infty$，
$$
   b_l+|c_l-c_k|\lesssim_\xi 2^{\xi(k-l)} b_k
                                    \qquad(k_*\le l\le k).
$$
令 $W=(V-c_k U_i)/(D_k b_k)$，有
$$
      \|\Pi_{R_k}W\|_2=1,\qquad \Pi_{R_k}W\perp\Pi_{R_k}U_i,\qquad
      \|\Pi_{R_l}W\|_2\lesssim_\xi 2^{\xi(k-l)}D_l/D_k .             \tag{4}
$$
末式以 (1) 上盖为 $C 2^{(\xi+\rho_0)(k-l)}$。起始支撑半径取 $s=(S+L+1)N$ 向上取整，因
$$
             \frac{1+|c_k|}{D_k b_k}
                    \lesssim\frac{1+2^{\xi k} b_k}{D_k b_k}
                    \lesssim 2^{(\rho_0+\xi)k},
$$
故在单位 $b(s)=(R_k/s)^{\rho_0+\xi}$ 下上确界至多为 $s$ 的固定幂，$U_i$ 部分用 $\|U_i\|_\infty\lesssim N^{2\nu_*}$。各起始位置差分的预测界在这一单位下亦成立。具体在应用 (2) 时，先在一个固定大倍数 $s$ 的被动正壁图中看原读数的矩，再以 Jensen 预测。对 $V$ 的那部分，给已有大壁的图在 $128(S+1)N$ 处再钉一壁，按有向密度比较差分所在的活动记录即可。若有必要，在传递前把起始倍率取得更大。于是可用[有限矩及整球记录](../relay/strong.md#保留整球记录)，对 $W/b(s)$ 以指数 $\rho_0+\xi$ 开始，(4) 控制整面范数，常数个更小档用起始矩。得到 $W$ 在 $R_k$ 单位下的真球预测强二阶预紧和各半径相容性。

遇到的磁场极限是 $\Phi\in\mathcal F$。半径 $2^{-m}$ 的极限范数由 (4)、(2) 至多为 $C_\xi 2^{(\xi+d(\Phi))m}$，故单位球极限的能量至多为 $\xi+d(\Phi)$。中心化与内部群型都保留，这个带内只能是首层。又由 (2) 前的结论，单位球极限与首层垂直，矛盾。得到 (3) 的第二式，求和即得第一式。


## 有限矩远端作用

取 $T=2^{J_i}\le N,\ R=TN,\ D_R=D_{J_i}$。在 $3<|u|<5$ 内的互离两球中取非零非负光滑窗 $f_1,g_1$，置
$$
 \begin{aligned}
     Y_i(h)&=\frac1{R^6g_R}\sum_{x,z}
                       h(x/R,z/R)\Re(P_x\bar P_z),\\
     Y_i&=Y_i(f_1\otimes g_1),\qquad
     H_i=E[U_i Y_i],\qquad
     \ell_i(V)=H_i^{-1}\operatorname{Cov}(V,Y_i).
 \end{aligned}
$$
$Y_i$ 此处只作外窗记号。由 (1)、(2) 后的首层配对或[定号 (3)](crest.md#原格记录)，
$$
          H_i\asymp D_R\gtrsim T^{-\rho_0},\qquad
                   H_i^{-1}\lesssim N^{\rho_0}.                     \tag{5}
$$
下界使用 $\mathcal F$ 上的统一正系数及固定互离窗。外窗上确界 $\lesssim R^{2\nu_*}\lesssim N^{4\nu_*}$。故尺度为 $cN$ 的厚层替换误差乘上外窗和归一因子后仍是指数小量，$c>0$ 可任意固定。

令 $\nu$ 为半径 $64(S+1)N$ 的被动正壁参考。对所有只读 $Q_{SN}$ 内活动投影的有界复 $V$，无中心化、差分或对称性要求，给任意预定 $D>0$，有
$$
 \boxed{\begin{aligned}
       |\ell_i(V)|&\le C\big[\|V\|_{L^M(\nu)}+N^{-D}\|V\|_\infty\big],\\
       |\ell_i(\tau_z V)-\ell_i(V)|
               &\le C\frac{|z|}{R}
                       \big[\|V\|_{L^M(\nu)}+N^{-D}\|V\|_\infty\big]
                         \qquad(|z|\le C_0 N).
 \end{aligned}}                                                     \tag{6}
$$
这里 $M$ 固定充分大，可依赖 $S,D$，常数可另读 $C_0$。用括号中的量作单位，设其为一。全格均值由[有向密度](../passage/cut.md#一次钉扎)有界，可减去。作内部 $O(2)$ 群平均，只减小范数。取实虚部后只需估计实不变读数。

对任意光滑 $h$ 支于固定稍扩的两球中，证明以 $\|h\|_{C^q}$ 为上界的同一结论，分母仍取 $H_i$。满足 (3) 前起始矩及上确界假设的读数，按 (3) 有 $\|\Pi_R V\|_2\lesssim D_R$，而 $Y_i(h)$ 在球外、二阶至多 $C\|h\|_\infty$，故可直接用 (5)。一般 $V$ 用[同时平移](../scalar/remote.md#同时平移两个窗)的光滑概率格窗 $k_N$，支在 $|w|<N/4$。将 $V,Y_i(h)$ 一同平移 $w$ 再平均，期望不变。平移后的外窗权在 $w/N$ 上乘一份紧支截断，取足够大的固定周期 $b$ 展开
$$
   h(u-w/R,v-w/R)=
     \sum_{m\in\mathbb Z^3}e^{2\pi\mathrm i m\cdot w/(bN)}
                       h_{i,m}(u,v),\qquad
    \|h_{i,m}\|_\infty\lesssim_q (1+|m|)^{-q}\|h\|_{C^q}.
$$
等式只在平移窗上需要，系数均在固定稍大互离球内支撑。近端换成
$$
               V_m=\sum_w k_N(w)e^{2\pi\mathrm i m\cdot w/(bN)}
                                      \tau_w V.
$$
差分全移到系数。用支撑参数 $4(S+1)$ 取 (3) 前的参考，在其内再钉每一份平移后的 $\nu$ 的硬壁。各观测支撑与新旧壁都有固定比例间隔。由有向密度及三角不等式，
$$
       \|\nabla^\gamma V_m\|_{L^M(\nu^+)}
              \lesssim_\gamma N^{-|\gamma|}(1+|m|)^{|\gamma|},
                       \qquad \|V_m\|_\infty\lesssim N^D .
$$
故除以 $C(1+|m|)^{k_1}$ 后可用 (3)，全程上确界只需规定一份 $D$。选 $q>k_1+3$ 可绝对求和。此证给 (6) 第一式。第二式对外权取一次平移差，$C^q$ 范数多出 $O(|z|/R)$，其余不变。

最后由定义及[峰值历史 (3)](anchor.md#先固定一对正窗再放大观测半径)，
$$
            \ell_i(U_i)=1,\qquad
       \sup_{|z|\le C_0 N}|\ell_i(\tau_z X_i)|
                         \lesssim T^{\rho_0-\rho}\to0 .             \tag{7}
$$
末式在平移中心先投半径 $R/2$ 的真球外，用外窗二阶矩和 (5)。它不要求 $X_i$ 本身在当地有一致的 $M$ 阶矩。
