# 只用稀疏内层与一个宏观尺度

**研究推导，待复核。** 三维最近邻临界自由 XY，沿用[第二次停止](second.md)的 W、$X_r,A_r,D_r,g_r$ 和 $\mathcal B_r$。这里允许平方泡图任意大，只检查少数二进尺度。对整数 $L$ 足够大，取 $b=\lceil\log_2 L\rceil$，$\eta=1/b$，定义
$$
       d_i^{(L)}=1+\max_{0\le u\le i}
                       2^{-2\eta(i-u)}D_{2^u}.
$$
用[下降纪录](../thin/weight.md)集合 $\mathcal R$。固定 $c_1,\kappa>0$，$a\ge0$，$0<\rho\le1$。假设在 $R=2^L$ 有
$$
      g_{R}\ge\kappa A_R,\qquad
              d_L^{(L)}\le E,\qquad 1\le E,P\le L^{c_1}.
$$
取 $J_1=\lceil\sqrt L\rceil$，$J_{j+1}=8192J_j$，末段 $2J_k\le L/2048<2J_{k+1}$。对 $1\le j\le k$，要求
$$
      \#\{i\in\mathcal R\cap[J_j,2J_j):
                       d_i^{(L)}\le P (L/J_j)^a\}
                        \ge\kappa J_j^\rho .                       \tag{1}
$$
则 W 蕴含
$$
        \boxed{\qquad L^\rho\lesssim
                            E^{3/2}P^3(\log L)^3 .\qquad}           \tag{2}
$$
例如，宏观尺度 $E\le L^{p_0}$，每段上至少有给定比例的下降纪录满足 $d_i^{(L)}\le L^{p_1}$，其余位置不另作要求。若 $3p_0/2+3p_1<1$，在 W 下这种宏观尺度只能有有限个。

## 需要限制到环带的二次和

令 $I_J$ 表示 (1) 的合格指标，$E_J=P(L/J)^a$。由 $(1+t)^{3/2} g_t\lesssim \sqrt{D_{2^u}}$ 于 $2^u\le t<2^{u+1}$，以及超过 $2^i$ 后的固定倍率只需单调性，得到[局部振幅 (1)](row.md)所需的 $M\lesssim\sqrt{E_J}$。因 $E_J^\eta$ 有常数上界，$\tau=3+O(\eta)$ 仍只付 $C E_J^{3/2}$。按[选中行和 (5)](power.md#只查选中的行和)，对每个所选 $s=8\cdot2^i$ 仍可取
$$
         \Lambda_s=C_K(1+\sqrt{D_s}E_J^{3/2}),\qquad
         k_s=\frac1{X_{2^i} E_J^3}\lesssim_K
                                    \frac{A_s}{\Lambda_s^2}.
$$
用这些 $k_s$ 和 $k_1=1$ 定义相同形式的 $\mathcal J$。

[随机改图](random.md)中，$H_*$ 涉及全部距离。为避免使用未选尺度，只保留真实环带。取同样的 $\mu,F^p,H=\mu^{\mathsf T}F^p\mu$，记 $\mathscr S$ 为所选 $s>1$ 的集合。置
$$
           H_{\rm loc}=\sum_{x\in S}\mu_x^2
                      +\sum_{s\in\mathscr S} A_s
                                \sum_{|x-y|\le 2s}\mu_x\mu_y .
$$
有
$$
 \sum_{s\in\mathscr S}\frac1{X_s}\sum_z
      \left(\sum_{x:\,s/32\le|x-z|\le s}\mu_x F^p_{xz}\right)^2
          \lesssim H(1+\log_+(H_{\rm loc}/H))^2 .                  \tag{3}
$$
事实上按[壳二次和 (4)](shell.md#所有壳的二次和)的分组，固定 $x,y$。每个 $s$ 上除去 $\mu_x\mu_y$ 后的贡献至多为下列较小者，
$$
   C A_s,\qquad C F^p_{xy}(1+\log_+(A_s/F^p_{xy})).
$$
只需用到 $F^p_{xz},F^p_{yz}$ 去掉端腿因子后仍至多 $C A_s$ 及一行的和至多 $X_s$，比较常数允许固定的 $32$。对 $2s\ge |x-y|$ 的允许半径，从最小的 $s_*$ 开始，$A_s\lesssim (s_*/s)A_{s_*}$。故仍至多有一个对数的壳数，只需把原来的 $A_{1\vee|x-y|}$ 换成 $A_{s_*}$。没有可取半径时该对无贡献。按 $F^p_{xy}\mu_x\mu_y$ 加权用相同的 Jensen，得到 (3)。

在随机版的[一个格胞共用的短壳 (3)](random.md#一个格胞共用的短壳)中，对距胞心大于 $4s$ 的源仍按原证明取 $l=s/8$，则所有保留系数满足 $s/32\le |x-z|\le s$。更近的源直接用该文 (1) 的逐点界。事实上从 $x$ 走第一步可得 $F^p_{xz}\le C q_x$，故这些源在 $m_x$ 中的贡献至多
$$
           C q_x s^3\sqrt{A_R}\,2^{-L/8}\le C q_x\sqrt{A_R}\,2^{-L/10}
$$
（$s\le8\cdot2^{L/2048}$）。将这部分移到二次和估计右边时，平方可放大两倍。按胞求和并用 $k_s s^3\lesssim_K X_s$，因 $\sum_s X_s\le C L 2^{3L/2048}$，总误差至多为 $C H$。所以该文 (5)、(6) 中 $H_*$ 均可换成 $H_{\rm loc}$。$s=1$ 仍用原来的单点估计。

由此[随机图命中 (2)](random.md#结论)在任意初态满足该页 (1) 时，只须检查 $N+Z_{\rm loc}\le L^{c_2}$，其中 $c_2$ 固定且
$$
    N=A_R|S|,\qquad
    Z_{\rm loc}=A_R\left(|S|+\sum_{s\in\mathscr S} A_s
                       \#\{(x,y)\in S^2:\ |x-y|\le 2s\}\right).
$$
这是因为只将 $Z_0$ 中的核同样换掉即可，$M_0$ 不变。确定性初态也包含在此版本内。

## 原始触面集与真正使用的距离

令 $\delta=c_0/E^2$，$S$ 为[深部点集](power.md#一份真空的深部容量)，$S_d$ 为其 $d\le x_1<2d$ 的一层，$\delta R\le d\le KR$。宏观处 $g_{cR}\gtrsim_{\kappa,c} A_R$ 对任意固定 $c>0$ 成立，由 $g_{R/2}\lesssim A_R$ 和轴向对数凸性外推。对 $1\le t\le 4KR$ 仍有
$$
                   g_t\lesssim_K
                           \sqrt E R^\eta (1+t)^{-3/2-\eta}.
$$
故前文 (6) 的访问点计数以及[反射差与层源 (2)](second.md#反射差与层源)全部保留。

在 $S$ 上 $N+Z_{\rm loc}$ 的期望上极限仍为 $L$ 的固定幂以内。确实 $N$ 用访问点计数。对 $Z_{\rm loc}$ 的每个选定半径，在[原始双访界](power.md#将容量用于普通桥)中只需对 $|x-y|\le2s$ 求和。每个跨面二点均至多 $C_K L^C A_R$。因此该半径贡献至多
$$
         C_K L^C A_R R^3 A_s (s^3 A_R^2 + X_{2s} A_R)+o(1)
                             \lesssim_K L^{C'} D_R D_s+o(1).
$$
这里 $s^3 A_R\le C X_s$ 由[两尺度上界](../../infrared/scale.md#结论与临界点)直接得到。$D_R\le E$，$D_s\lesssim E_J$，共至多 $L$ 项。由大度数截断带来的误差在每层都是 $O(e^{-cL^2})$，可求和。于是仍可在所有层同时使用一个固定幂截断。

## 只更换每段的门槛

在[深部容量的分段证明](power.md#一份真空的深部容量)取
$$
         T_j=c\frac{J_j^\rho}{P^3 (L/J_j)^{3a}} .
$$
因为单个成功的下降纪录仍给至少 $c/E_{J_j}^3$，(1) 正好给出所需的抽样数。选择固定误差幂 $D>40+10a+10c_1$，再取充分大的固定试验次数使每段失败率主项 $q<8192^{-2D}$。条件试验的几何不变，$c$ 可取决于 $\kappa$ 及试验次数。将原证明的几何级数 $8192^{4u}$ 换为 $8192^{(\rho+3a)u}$，得到
$$
        A_R\overline{\mathbb E} C_{\mathcal J}(S_d)
             \lesssim_K \frac{P^3}{L^\rho}\, E\sqrt{R/d}.
$$
最后使用[六份按先后次序停止](second.md#六份按先后次序停止)的两条命中上界。在原始图及四份参数改图中均用本页 (3) 得到的随机图版本。若 $c_1$ 大，可将 [随机图 (2)](random.md#结论) 中的 $L^{-10}$ 改成 $L^{-D}$，只要在该页 (7) 以前把两个截断幂次 $30,12$ 换成 $3D,D+2$。深层求和仍用 $\sum_d\sqrt{R/d}\min(1,dE/R)\lesssim\sqrt E$，其余位置仍由同一个浅层和远面估计控制。由此得到 (2)。
