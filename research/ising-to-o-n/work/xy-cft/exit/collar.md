# 无标度律时的开壳分隔

**条件推导，待复核。** 在三维 $\beta_\chi$ 全格自由 XY 的任一磁场收敛子列上工作，极限记作 $\Phi$。下面的结论不要求二点的全历史幂界、尺度不动性或共形性，可用在[非高斯复返子列](../../non-gaussianity/recurrence/README.md)。附加的有限资料屏蔽尚未得到。

## 固定的有限资料

以 $a=1/L$ 为格距，$Q_r$ 为开立方体，$C(u,v)=Q_v\setminus\overline Q_u$。$A_r,B_R$ 表 $Q_r,\overline Q_R^c$ 的原格点全部真自旋。令 $\mathcal A_r,\mathcal B_R,\mathcal C(u,v)$ 分别表示相同开集内光滑紧支磁窗生成的连续事件域。对记录 $U$ 记
$$
       c(A,B;U)=\left\|\mathcal L(A,B)
       -\int\mathcal L(A\mid U)\otimes\mathcal L(B\mid U)\,d\mathcal L(U)
                  \right\|_{\rm TV}.
$$

所用条件是对一族稠密的 $0<r<u<v<R$ 及每个 $\epsilon>0$，在 $C(u,v)$ 中选**固定有限**个光滑磁窗及固定有限个区间分箱，组成字母 $U_a$，满足
$$
                    \limsup_{a\downarrow0}c(A_r,B_R;U_a)<\epsilon .
                                                                    \tag{F}
$$
取窗的分箱边界在极限无质量。磁窗直接用体格点和。取下列替代口径也成立。

* 可给有限窗组叠加与自旋独立的固定高斯噪声，对两个不相交的壳使用独立噪声。
* 也可只在[确定真角表](noise.md)上计算这些积分，格宽 $l^3/(b^2 L^3)\to 2/t$，每格固定有限路，$t$ 只需是任意固定正常数，可依赖所选摘要。极限读数是相应的有噪声磁窗。
* 可只用格宽满足 $l^3=o(X_L)$ 的每格一个预定点，读[确定稀疏恢复](sample.md)的加权格点和，极限读数与普通体窗相同。

每个口径的条件都单独足够。所需事实是对任意两道正距壳的固定字母有联合极限，给定 $\Phi$ 后各字母依本壳的磁窗及独立随机数生成。真角表版本对不同壳取不同的格宽也成立，在[稀疏矩展开](noise.md)中，两壳之间的所有腿已有固定正距，不产生跨壳白噪声收缩。也可用[微盒外部的总变差替换](hole.md)在两壳分别替换固定读数。为免零质量字母的问题，可预先将这样的字母合并到任一有正质量的字母，$c$ 的变化至多是合并掉的总概率的两倍。

## 结论

设 (F) 成立。

1. 每对 $0<r<R$ 的原格分离密度 $K_a(r,R)$ 在各自真实边缘乘积下一致可积，连续端有密度 $K(r,R)$。
2. 在几乎每对 $0<r<R$，对任意 $r_a\to r,R_a\to R$，均有 $K_a(r_a,R_a)\to K(r,R)$ 在两份独立的磁窗耦合上 $L^1$ 强收敛。对这样的半径可同时使 $K(r,R)$ 由**任意**两道本侧的正宽贴边开壳读取。
3. 对**所有**中心和 $0<s<r$，
$$
              \boxed{\quad
              \mathcal A_s\ \perp\!\!\!\perp\ \mathcal B_r
                                      \ \big|\ \mathcal C(s,r).
              \quad}                                                \tag{1}
$$
这里第 3 项对全部半径，第 2 项的格点强收敛只对好半径给出。

## 一　两道有限表

套用[两道壳的量化](../pressure/kernel.md#一对两个壳分别量化)。给定 $r<R$，在两端之间放两道正距壳，按 (F) 取字母 $U_a,V_a$，先把联合律换成按 $U_a$ 的条件乘积，再把 $U_a,B_R$ 的联合律换成按 $V_a$ 的条件乘积。稠密四元组足够，因为可在内端稍为放大、外端稍为移近时验证再取边缘。误差上极限至多 $2\epsilon$。这给出 $K_a$ 的近似，写在两份独立系统上为
$$
      \mathbb E_{\rm prod}\left[
       \frac{\Pr(U_a=i,V_a=j)}{\Pr(U_a=i)\Pr(V_a=j)}
                           \bigg|_{i=U_a,\ j=V'_a}
                  \,\middle|\, A_r,B'_R\right].
$$
两个字母可按前段合并全部零极限质量的取值，故近似一致有界，得一致可积性。有限磁窗划分的密度鞅给连续端绝对连续性。这个论证只需 (F)，不使用全壳噪声似然。

取 $\varphi(x)=x^2/(1+x)$，记 $J(r,R)=\mathbb E_{\rm prod}\varphi(K(r,R))$，$J_a$ 同理。对 $0<h<r,\ R<k$，另记
$$
     J_{h,k}(r,R)
     =\mathbb E_{\rm prod}\varphi\!\left(
       \mathbb E_{\rm prod}[K(r,R)\mid
                        \mathcal C(h,r),\mathcal C'(R,k)]\right).
$$
任意小 $\delta>0$ 下，把两检测壳分别放在 $C(r,r+\delta)$、$C(R-\delta,R)$，得
$$
 \begin{aligned}
   J(r,R)&\le\liminf_a J_a(r_a,R_a)
          \le\limsup_a J_a(r_a,R_a)\\
         &\le J_{h,k}(r+\delta,R-\delta)\le J(r+\delta,R-\delta).
 \end{aligned}                                                       \tag{2}
$$
第一项用严格在两侧内部的任意有限磁窗划分。倒数第二项先对近似条件平均用 Jensen，因 $\varphi$ 为一 Lipschitz，误差随 $\epsilon$ 趋零。固定字母的联合律先取极限，此时每个字母是相应连续壳的独立随机化，由数据处理得上界。以上只需 $r_a,R_a$ 最终位于检测壳的端外。

## 二　所有内侧开壳

$J$ 与每个 $J_{h,k}$ 都随 $r$ 增、$R$ 减而不减。沿直线 $(r,R)\mapsto(r+\delta,R-\delta)$ 用单调函数的几乎处处连续及 Fubini。对所有正有理 $h,k$ 同时取满测集，故几乎每个 $(r,R)$ 在 (2) 送 $\delta\downarrow0$ 时有
$$
      \lim_a J_a(r_a,R_a)=J(r,R)=J_{h,k}(r,R)
                       \qquad (h<r<R<k,\ h,k\text{ 有理}).
$$
按[严格凸积分的论证](../pressure/kernel.md#三从积分相等到强收敛)，第一等式给 $L^1$ 强收敛。第二等式和严格凸性给条件平均不改变 $K(r,R)$。两道贴边开壳再薄也各含一道这样的有理端点开壳，得第 2 项。

给定任意 $0<s<r$，在该满测集中挑选 $r_j\uparrow r$、$R_j\downarrow r$，始终 $s<r_j<r<R_j$。$K(r_j,R_j)$ 在第一份记录上只依赖 $\mathcal C(s,r_j)$，故
$$
       \mathcal A_s\ \perp\!\!\!\perp\ \mathcal B_{R_j}
                              \ \big|\ \mathcal C(s,r_j) .
$$
固定 $j_0$，取 $\mathcal A_s,\mathcal B_{R_{j_0}}$ 中任意两个有界变量，以上等式对所有 $j\ge j_0$ 适用。条件事件域随 $j$ 增加，穷尽 $\mathcal C(s,r)$，由条件均值鞅得到极限等式。再送 $j_0\to\infty$，由光滑紧支窗穷尽 $\mathcal B_r$，得 (1)。平移不变性允许任意中心。本步只从内侧增加开壳，无需假设从外侧收缩开壳时的右连续性。

## 三　好半径内的加密与反向蕴含

给定任意 $r<u<v<R$，可取 $r<r'<u<u'<v$ 使 $(r',u')$ 满足第 2 项。记 $H'$ 为 $C(u',v)$ 内的全部真记录。则 $A_{r'}$ 与 $H'$ 的联合密度可在边缘乘积下由固定有限个 $A_{r'}$ 与 $H'$ 内部磁窗的有界 Lipschitz 函数作任意精度的一阶逼近。理由是 $A_{r'}$ 与 $B_{u'}$ 的密度只依赖 $B_{u'}$ 的第一格层，且极限只需 $C(u',v)$。

因此只要 $\mathcal D_a$ 是由 $H'$ 生成的资料，能在均方下恢复其中每个固定光滑窗，就有
$$
 \begin{aligned}
    \mathbb E\|\mathcal L(A_{r'}\mid H')-
                      \mathcal L(A_{r'}\mid\mathcal D_a)\|_{\rm TV}&\longrightarrow0,\\
    \mathbb E\|\mathcal L(A_r,B_R\mid\mathcal D_a)
       -\mathcal L(A_r\mid\mathcal D_a)\otimes
                    \mathcal L(B_R\mid\mathcal D_a)\|_{\rm TV}&\longrightarrow0 .
 \end{aligned}                                                       \tag{3}
$$
可允许独立随机数。第一式由联合密度的逼近和条件平均压缩，第二式由 $H'$ 分隔及第一式。可取任意 $l^3=o(X_L)$ 的[逐胞确定取样](sample.md)和任意缓慢趋于无穷个数的稠密磁窗，亦可取这些点的全部真角。$u'$ 可在 $u,v$ 间几乎处处选取，$r'$ 随之选定。这里不允许随意再给出位于 $u,u'$ 之间的其它资料。

反过来，在上述好半径上，只要对每批越来越精细的有限窗分箱有 (3) 的第二式，其中分箱数目和精度可**任意慢**增加，则可选定一个固定编号使该式的上极限小于给定 $\epsilon$，否则沿失败子列按对角法矛盾。窗和阈值可预先取可数稠密测试和避开极限原子的稠密分点。取固定有限个体格点和作分箱即得 (F)。也可叠加逐渐减弱的独立高斯，或在每个固定编号处使用相应固定精度的稀疏真角读数后再加密。必要性方向中恢复固定窗只用[二阶误差](sample.md)和分箱截尾的高矩界。由此三种有限资料口径给出相同的屏蔽条件，全部仍需原格点的实质估计。
