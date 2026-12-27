# 弱桥在补块上走时的终窗能量

**研究推导，待复核。** 沿用[同一终窗](../overlap/weighted.md#两张角表)的全部假设和单位。三维零场最近邻单位球面，$N=3,4$，在偶周期磁化率端点按原温度取周期热力学极限，W、$3/2<\rho<2$ 的宽二荷纪录、向外幂和有效尺度。取合格图 $q$，$f$ 是非负非零光滑磁窗，弱端 $W$ 任意，$V_q(W,f)=1$，$m=s^3 b_s$。在 $\nu=\mu^q_{W,f}$ 的任一真实停法 $\sigma$ 给出已读资料，选一个格点集 $D$，限于 $f$ 有正底的内紧盒。未停或已经结束时取空集。用 $p$ 表弱桥的末图，$L(D)$ 表原始时间和除以 $m$。假定
$$
         \int d\nu\int L(D)\,d\mu^p_{f,f}\longrightarrow0 .        \tag{1}
$$

## 将整条主桥交给补块

加实场 $\lambda Y(f)$，$\lambda\ge1$。在 $A=(Y,Z)$ 与补块 $B$ 间给出分块平方半径。$A$ 的带场横向二点为 $H$，$v_i=H(i,f)$。补块零场一根实轴的条件核为 $K$。各实轴在实际坐标上乘 $\sqrt2$。用 $\mathcal B_\lambda$ 表先按带场半径取样，再在 **$B$ 块**读一条 $W\to f$ 未归一桥的测度，故 $v$ 从头至尾不变。记 $K_t$ 为在 $B$ 扣到 $t$ 时的核。由 Ising 或圆周的 Ginibre 比较，$K_t$ 逐项递减。给定非负光滑钟 $\psi$，支在上述内紧区，令
$$
        r_i=\psi(i/s)v_i/m,\qquad r_D=r\mathbf1_D .
$$
记 $\operatorname{Lim}$ 为先按上述次序取格距上极限，然后取 $\lambda\to\infty$ 上极限。则
$$
  \boxed{\qquad
    \operatorname{Lim}\mathcal B_\lambda K_\sigma(r_D,r_D)=0.
       \qquad}                                                     \tag{2}
$$
与[全桥走角平面](../overlap/weighted.md#两臂换成三臂)相比，(2) 允许把 $\sigma$ 以后的主桥用量全部加回到读能量的那一块。$D$ 也可以改成整个内紧盒，此时不假设 (1)，结论改成上极限有限。

### 一刀以前不作交换

从 $\mathcal B_\lambda$ 给出半径和至 $\sigma$ 已用的步列、时间，但暂不付余桥的质量 $\kappa=K_\sigma(x,f)$，$x$ 是活动格点。记这一前缀测度为 $\mathcal R$，仅取成功且未结束的前缀。即在真实时间的乘积密度中把已读段保留，剩下的末端续接未付，$\mathcal R\kappa$ 正是给出这些资料的边缘测度。可以只取 $\kappa>0$ 的前缀。以下写 $K=K_\sigma$，$P_B(xf;ij)$ 表剩余 $B$ 表上两条指定桥的共表质量，$P_A(if;jf)$ 在 $A$ 表取同样的读数，实场留在余表。给定分块后
$$
   \kappa K(i,j)\le\widehat E_B X_x X_f X_i X_j
         =P_B(xf;ij)+P_B(xi;jf)+P_B(xj;if)=:U_{ij}.                \tag{3}
$$
补块为 Ising 时直接用第二 Griffiths，圆周时再给出 $X$ 的平方，按[同一横色两对](../overlap/weighted.md#两臂换成三臂)的证明。右侧保留三种指定配法，因而允许点位重合。又由[角图双臂](../duplicate/angle.md#逐路差和双角上界)，
$$
 0\le v_i v_j-P_A(if;jf)
      \le\lambda^{-1}\sqrt{2P_A(if;jf)H(i,j)} .
$$

把 $U_{ij}P_A(if;jf)$ 乘 $\psi_i\psi_j/m^2$，在 $\mathcal R$ 下积分，并取 $i,j\in D$。按[共表染色](../traceaxis/color.md#一份公共的底层测度)接回真实路径，(3) 右端第一项把余桥接完，另开一条 $f\to f$ 桥在 $i,j$ 按此次序有两枚时间。第二项把 $x\to i$ 和 $i\to f$ 接作主桥，另两臂在 $j$ 接成另开桥。第三项只交换 $i,j$。前缀在三种读法里相同。**三项都留下另开桥在 $D$ 至少一次时间**。所以由[固定场撤去及高矩](../frame/fresh.md#两份带场测度)、(1)，该总积分在固定场强的格距极限为零。

对误差去掉选集。记 $[Q]_d$ 为对 $\mathcal R$ 和 $1\vee|i-j|_\infty\asymp ds$ 的二进档按上述权求和积分。由刚才的三种读法，
$$
 [U_{ij}P_A(if;jf)]_d\lesssim_\epsilon d^{3-\rho-\epsilon},
 \qquad
 [U_{ij}H(i,j)]_d\lesssim_\epsilon d^{3-2\rho-\epsilon}.             \tag{4}
$$
首式中不同桥的两枚时间也由一条桥的最大胞时间乘另一条桥的全盒时间控制。次式中 $P_B(xf;ij)H(i,j)$ 是真实主桥后在末图读的一份横向二荷，另两项均为主桥有序二访。由[末图两档](../frame/fresh.md#重合位置的费用)与[弱桥分格](../overlap/weighted.md#两臂换成三臂)得到两式。常数在固定场时可依赖场强，在逐固定档的格距上极限可取为共同的。于是先去尾档，再用 $3-3\rho/2-\epsilon>0$，逐档 Cauchy 后误差上极限至多 $C/\lambda$。这就得到 (2) 及整盒上界。

## 改用条件终点的一个充分条件

设在同一份 $\mathcal R\kappa$ 下
$$
      \ell_i=\frac{K(x,i) f_i}{\kappa},\qquad
      u_i=\frac{\psi(i/s)K(x,i)}{m\kappa}.
$$
$\ell$ 是给出平方半径和前缀时的真实终点分布，$f_i$ 含磁单位。记 $Y_D$ 为主桥在 $\sigma$ 以后的 $\psi\mathbf1_D$ 时间。则
$$
 \boxed{\quad
     \tfrac12\mathcal B_\lambda Y_D^2
       \le \mathcal R\kappa\,K(u,r_D)
       \le \sqrt{\mathcal B_\lambda K_\sigma(r_D,r_D)}
                       \sqrt{\mathcal R\kappa\,K(u,u)} .
       \quad}                                                       \tag{5}
$$
这里 $\mathcal R\kappa\,K(u,r_D)$ 表积分。确实先在两枚时间均落在 $D$ 时，把末段染 $A$，第一段和中段均染 $B$。给出第一枚时间 $i$ 以前的 $B$ 段 $\chi:x\to i$ 后，余下两段的质量为 $K_{\sigma+|\chi|}(i,j)v_j$。用单调性上控为 $K(i,j)v_j$，再放开第一枚的 $D$ 限制即得首式。末式只用同一核的 Cauchy。这一步没有除以活动点在**另一块**的响应。

取 $\psi$ 在选集所在紧盒有正底，$e_s=b_s/\sqrt{g_s}$。若对每个所需停法有
$$
 \operatorname{Lim}
   \mathcal R\kappa\, e_s^{-2}
          \sum_{i,j\in\operatorname{supp}\psi} \ell_i\ell_j K(i,j)<\infty ,
                                                                     \tag{6}
$$
则 (1) 推出 $\int Y_D^2\,d\nu\to0$。确实 $u_i\lesssim\ell_i/e_s$，再用 (2)、(5) 与固定场撤去即可。因而在此条件下得到[一访绝对连续性](../frame/column.md#尚未消去的量)。

(6) 只是一项充分条件。两个终点在同一份资料下独立抽取，核在余桥**尚未走过**时读。[分离两枚时间的末图界](chord.md#旧路后的一根弱桥)使用的核和抽样方式均不相同，不能直接代替 (6)。尤其若 $b_s/g_s\to0$，即使普通磁尺度的 $O(g_s)$ 也不够。
