# 分别定荷后有限时间的旋转关联衰减

取三维最近邻球面铁磁，固定 $\beta>0$、$N\ge2$。沿用[纵边中点转移](charge-wave.md#一在纵边中间作用) $K=C^{1/2}e^W C^{1/2}$，横截面是边长 $L\ge4$ 的二维周期格，面积 $A=L^2$。可按任意一组正交平面分别指定整数荷 $\mathbf q$。也可以只指定各荷的和。对任意正整数 $a$ 记
$$
       \langle O\rangle_{a,\mathbf q}
         =\operatorname{Tr}_{\mathbf q}(K^a O)/
                                     \operatorname{Tr}_{\mathbf q} K^a .
$$
不假设荷数或其密度有界。以下为研究证明，待复核。

## 结论

以第一个平面的单点荷 $Q_{1,i}$ 作转动。取有界单点算子 $F_i,G_j$，关心的乘积保持指定的全层荷，且在两个单点转动下的权分别为 $+1,-1$。也就是
$e^{\mathrm i u Q_{1,i}}F_i e^{-\mathrm i u Q_{1,i}}=e^{\mathrm i u} F_i$，$G_j$ 用负号。则有常数 $C,c>0$ 只依赖 $\beta$，使
$$
       \boxed{\quad
           |\langle F_i G_j\rangle_{a,\mathbf q}|
             \le C\|F_i\|\|G_j\|(1+d(i,j))^{-c/a}.
                   \quad}                                           \tag{1}
$$
$d$ 为横截面最短格距。乘法自旋读数和有限球谐次数间的跃迁都适用。特别可用 $F_i=z_1(s_i),\ G_j=\bar z_1(s_j)$。这是一条在投影到荷空间后成立的界，未将固定荷的自旋积分假定为正概率。

对于 $N\ge4$，固定两个平面的荷 $q_1,q_2\ge0$，$q_1+q_2\le A$。设 $q_i/A$ 均有严格正的下极限。有**同一个**有界单点算子 $F$，第一荷加一、第二荷减一，令 $\bar F=A^{-1}\sum_i F_i$。则
$$
 \boxed{\begin{aligned}
       &\langle\bar F^*\bar F\rangle_{a,\mathbf q}\longrightarrow0
                                          &&(a=o(\log L)),\\
       &\liminf_{L\to\infty}\lim_{a\to\infty}
                        \langle\bar F^*\bar F\rangle_{a,\mathbf q}>0 .
 \end{aligned}}                                                      \tag{2}
$$
第一行还可得 $C\|F\|^2 L^{-c'/a}$ 上界。第二行只用全层升降和次数截尾，不要求对偶压强可微。未证明 $a$ 达到对数阶即已有序。

更强地，令 $Z_m(a)$ 是这两个平面分别指定荷 $q/2+m,q/2-m$ 的热迹，$q\le A$。当 $0\le m<m+h\le q/2$ 且 $h\ge\delta A$ 时，$Z_{m+h}(a)/Z_m(a)\le C_\delta\exp(-c_\delta A e^{-C_\delta a})$。见第四节 (8)。

## 一　有限时间的复旋转

对任意实表 $h$，将每个点在第一平面转过 $u h_i$，$u$ 先取实数。相应幺正共轭保持指定扇区，与 $C$ 对易，只将 $W$ 换成 $W_u$。原迹不变，因此
$$
   \operatorname{Tr}_{\mathbf q} (K^a F_i G_j)
    =e^{\mathrm i u(h_i-h_j)}
                \operatorname{Tr}_{\mathbf q}(K_u^a F_iG_j),
        \qquad K_u=C^{1/2}e^{W_u}C^{1/2}.
$$
右端按此式关于 $u$ 整，紧集上一致有界的乘子夹在两个 Hilbert–Schmidt 算子之间，故可令 $u=\mathrm i$。核的逐边模给
$$
       \operatorname{Re}W_{\mathrm i}-W\le
                   B(h)=\beta\sum_{x\sim y}[\cosh(h_x-h_y)-1].
$$
每边只计一次。为把这一步用于定荷的迹，令 $D=e^{W/2}C^{1/2}$，写 $D=V K^{1/2}$ 为极分解。它与固定荷投影对易，且 $W_{\mathrm i}-W$ 的乘子也保持各个全层荷。因此在指定扇区内
$$
    K_{\mathrm i}=K^{1/2} V^* e^{W_{\mathrm i}-W}V K^{1/2},
       \qquad
    \|K_{\mathrm i}\|_a\le e^{B(h)}\|K\|_a .
$$
右边范数是 Schatten $a$ 范数，估计用两个 $2a$ 范数和中间乘子的算子范数。再用一次 Schatten Hölder 得
$$
        |\langle F_iG_j\rangle_{a,\mathbf q}|
                 \le\|F_i\|\|G_j\| e^{-h_i+h_j+aB(h)}.              \tag{3}
$$
这一做法避免了在荷投影的振荡积分中直接取模。

令 $R=d_\infty(i,j)$，取
$$
   h_x=\frac{\delta}{a}
           \left[\log\frac{1+R}{1+d_\infty(i,x)}\right]_+ .
$$
相邻点距中心的较小距离为 $r<R$ 时，梯度至多 $\delta/[a(1+r)]$。这样的边至多 $C(r+1)$ 条，故 $0<\delta\le1$ 时
$a B(h)\le C\beta\delta^2\log(1+R)/a$。选只依赖 $\beta$ 的充分小 $\delta$，即得 (1)，换成最短格距只损失常数。把 $c$ 减到至多一，按距离圈求和即给 (2) 第一行。

下文用到同一计算的乘积版。设一组点两两的 $d_\infty$ 距离大于 $2R+1$，$1\le R<L/2$。各点任取一个权 $\sigma_i=\pm1$ 的有界算子 $B_i$。只读指定空间上的压缩，荷改变时迹自动为零。则
$$
     \left|\left\langle\prod_i B_i\right\rangle_{a,\mathbf q}\right|
                      \le\prod_i\left((1+R)^{-c/a}\|B_i\|\right).    \tag{4}
$$
在每个点分别放置上述函数乘 $\sigma_i$，边梯度的支撑互不相交。(3) 的迹论证对整个乘积有效。这里用 $d_\infty$，没有换距常数。

## 二　定荷首态读数

从此取 $N\ge4$ 和两个平面，记 $q=q_1+q_2$，$0\le q_i,\ q\le A$。在 $U(2)$ 中按 Pauli 矩阵的一半取三个生成元 $J_b=\sum_i J_{b,i}$，$J_3=(Q_1-Q_2)/2$。取 $J_\pm=J_1\pm\mathrm iJ_2$。按[总荷首空间 (2)](charge-order.md#一总荷空间)，各分荷的单位首向量 $\psi_{q_1,q_2}$ 在 $\operatorname{Sym}^q\mathbb C^2$ 中恰为相应单位权向量，可约定相位使
$$
         J_+\psi_{q_1,q_2}
                 =\sqrt{(q_1+1)q_2}\ \psi_{q_1+1,q_2-1}
                     \qquad(q_2\ge1).                                \tag{5}
$$
$J_{+,i}$ 是单点升算子，$N_i$ 为该点球谐次数。取
$$
                     F_i=\mathbf1_{\{N_i\le D\}}J_{+,i}.
$$
各单点生成元保持球谐次数，限制到次数 $n$ 后范数至多 $C n$，因为它们是 $n$ 个一次张量槽上单槽算子的和再限制到对称无迹张量。

这里给一个对全部时间都有效的截断。取充分小的 $b>0$，置
$Y=\sum_i N_i\log(1+N_i)$。有只依赖 $\beta,N$ 的 $C$ 使
$$
                     \langle e^{bY}\rangle_{a,\mathbf q}
                                     \le e^{CA}.                      \tag{6}
$$
事实上该定荷密度矩阵在全空间上至多为 $K/\lambda_q$，因 $K^a\le\lambda_q^{a-1}K$ 在此扇区成立，且分母至少为 $\lambda_q^a$。又 $K\le e^{2\beta A} C$，此处的 $C$ 是纵边卷积。单点卷积在次数 $n$ 上的本征值至多为 $\sum_{k\ge n}\beta^k/k!$，重数至多多项式增长。因此 $\operatorname{Tr}(K e^{bY})\le e^{C' A}$，无界乘子可先按次数截断。另一方面在 $q$ 个不同点分别取 $q_1$ 份 $z_1$ 和 $q_2$ 份 $z_2$，其余用常数，归一化乘积作试验，由 $K\ge e^{-2\beta A}C$ 及单点零次、一次本征值严格正，得 $\lambda_q\ge e^{-C''A}$。这就证明 (6)，亦适用于只指定总荷 $q$ 的密度矩阵。

于是 $\langle(Y/A)^2\rangle$ 一致有界，按 $\mathbb P(Y>t A)\le\min(1,e^{(C-bt)A})$ 积分即可。在每个次数表上
$$
          \|J_+/A-\bar F\|\le C\,\frac{Y}{A\log(1+D)} .
$$
先固定 $L$ 送 $a\to\infty$，指定两荷的密度矩阵依迹范数趋于对应的单重首态投影，(6) 也由单调截断传到首态。故 (5) 除以 $A$ 后，用 $\bar F$ 替换的向量误差至多为 $C/\log(1+D)$。当两个荷密度下极限均正时，取充分大的固定 $D$ 即得 (2) 第二行。

## 三　横向总角动量的大偏差

取任意固定 $\epsilon>0$。仍在上述分别定荷的密度矩阵中读 $J_1$ 的谱，虽 $J_1$ 不保持这两个荷，谱投影的压缩仍给概率。存在只依赖 $\epsilon,\beta,N$ 的 $c_\epsilon,C_\epsilon>0$ 使
$$
 \boxed{\quad
    \mathbb P_{a,\mathbf q}(|J_1|\ge\epsilon A)
       \le C_\epsilon\exp\{-c_\epsilon A e^{-C_\epsilon a}\}.
      \quad}                                                         \tag{7}
$$
只指定总荷时亦成立。$a$ 可取任意正整数，右端在大 $a$ 时允许变得平凡。

先由 (6) 选定充分大的 $D$，使
$$
   \mathbb P_{a,\mathbf q}\left(\left|J_1-\sum_i B_i\right|
                                      \ge\epsilon A/2\right)
                \le e^{-A},\qquad B_i=\mathbf1_{\{N_i\le D\}}J_{1,i}.
$$
这里所有读数对易，余项的模至多为 $C Y/\log(1+D)$。取 $M\ge1$ 同时控制 $\|B_i\|$ 和分解 $B_i=(F_i+F_i^*)/2$ 中两项的范数和。

用 $k\le C(1+R)^2$ 种颜色将格点分组，同组内距离大于 $2R+1$，直接贪心着色。对同一组 $S$，当 $|t|M\le1$ 时，用谱演算
$$
      0\le \prod_{i\in S} e^{t B_i}
         \le\prod_{i\in S}\big[(1+2t^2M^2)I+t B_i\big].
$$
右侧展开，逐项按 (4) 估计，得
$$
    \left\langle\exp\left(t\sum_{i\in S} B_i\right)\right\rangle
         \le\exp\left\{|S|\left(2t^2 M^2+|t| M (1+R)^{-c/a}\right)\right\}.
$$
在所有 $B_i$ 的联合谱概率上对不同颜色作普通 Hölder，取 $t=ks$，得到
$$
     \log\left\langle\exp\left(s\sum_i B_i\right)\right\rangle
              \le A\left(2k s^2 M^2+|s| M (1+R)^{-c/a}\right).
$$
取整数 $R\le e^{C_\epsilon' a}$ 使 $M(1+R)^{-c/a}\le\epsilon/8$。若 $R\ge L/2$，增大 (7) 的常数即可直接用概率至多一。否则取 $|s|=c_{\epsilon,M}/k$ 使 $2k|s| M^2\le\epsilon/8$ 且 $k|s|M\le1$，在两侧用指数 Markov 即得 (7)。

## 四　分荷热迹的严格分离

固定 $q\le A$，在 $Q_1+Q_2=q$ 内再指定 $J_3=m$，写
$$
      Z_m(a)=\operatorname{Tr}_{q/2+m,\,q/2-m}K^a .
$$
取任意固定 $\delta>0$，令 $0\le m<m+h\le q/2$，两个荷均为整数，$h\ge\delta A$。则
$$
       \boxed{\quad
            \frac{Z_{m+h}(a)}{Z_m(a)}
              \le C_\delta\exp\{-c_\delta A e^{-C_\delta a}\}.
              \quad}                                                \tag{8}
$$
常数还可依赖 $\beta,N$。因此每个固定 $a$，两个分荷的差增大至少 $2\delta A$ 时，单位面积的对数热迹损失有严格正的下极限。一切分配用[同一个首值](charge-sum.md#定理)归一化后比较仍成立。若 $a=o(\log L)$，比值亦趋零。相反，先固定 $L$ 令 $a\to\infty$，由两端首值相同且分别单重，比值趋于一。

在总荷 $q$ 上将 $K$ 的每个正本征空间作 $\mathrm{SU}(2)$ 分解。每个自旋 $j$ 的副本含 $-j,-j+1,\ldots,j$ 各一次，中心 $-I$ 作用为 $(-1)^q$，故所有 $j$ 与 $m$ 的差为整数。因而 $Z_{m+h}(a)/Z_m(a)$ 恰为定 $m$ 的谱混合中 $j\ge m+h$ 的概率。在任一这样的副本内，单位权向量 $|j,m\rangle$ 满足
$$
         \langle j,m|J_1^2|j,m\rangle
                   =\tfrac12(j(j+1)-m^2),\qquad \|J_1\|=j .
$$
由 $m\le A/2,\ j-m\ge\delta A$，有 $m/j\le(1+2\delta)^{-1}$。上式二阶矩至少为 $b_\delta j^2$，其中 $b_\delta=[1-(1+2\delta)^{-2}]/2$。故在该向量上，$|J_1|\ge\sqrt{b_\delta/2}\,\delta A$ 的概率至少为 $b_\delta/2$。对所有这样的副本求和，再用 (7)，就有 (8)。

(8) 比[分别定荷热迹的绝对下界](charge-split.md)多给出分配间的比较。它仍未控制时间与 $L$ 同阶的临界立方体，也未比较这些空间的首值和真空首值之比。
