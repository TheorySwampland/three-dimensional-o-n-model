# 任意稀少同号表以后，平均的同点双标记还保留相对质量

**研究推导，待复核。** 三维最近邻铁磁单位球面，固定有限整数 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md)的平移不变态，先送热力学极限。用[两尺度牛顿极限](../arrival/ratio.md)的记号，$z=s^1+\mathrm i s^2$，$V(f,g)=\langle z_f\bar z_g\rangle$，$g_R=V(0,R e_1)$，$b_R^2=\langle z_0^2\bar z_{R e_1}^2\rangle$，$c_R=b_R/(\sqrt2\,g_R)$。假设 W，取 $r\to\infty,\ s/r\to\infty$ 两个可积二荷牛顿尺度，要求 $s g_s/(r g_r)\to1,\ c_s/c_r\to1$。允许 $r g_r\to0$ 和 $c_r\to0$。若 $\limsup Rg_R>0$，由[全部充分大半径的比较](../plateau/drift.md#全部充分大的半径可用)，只需两半径分离且 $c_s/c_r\to1$。

## 结论

取外尺度的非负光滑厚壳 $h_s$，$V(0,h_s)=1$。写
$$
   W=\sqrt{g_r}\,h_s,\qquad I_i=\delta_i/\sqrt{g_r},\qquad
   [u]_r(i)=\frac{u(i/r)}{r^3\sqrt{g_r}} .
$$
固定非负光滑紧支函数 $v$，$\int v=1$，记 $\pi_i=v(i/r)/\sum_jv(j/r)$。取任意 $k$ 枚正标记 $P=\prod_{a=1}^k z_{f_a}$，$f_a\ge0$，$k$ 固定，允许所有位置重合。设
$$
     A_P(B)=\langle P e^{\bar z_B}\rangle,\qquad A_P(W)>0 .
$$
那么
$$
 \boxed{\quad
      \sum_i\pi_i\left|
        \frac{A_{P z_{I_i}^2}(W)}{c_r A_P(W)}-1\right|
                                      \longrightarrow0 .
       \quad}                                                     \tag{1}
$$
收敛对任意这样的 $P$ 一致，未要求 $A_P(W)$ 的下界。特别取 $P=z_0^k$，换回 $h_s$ 后 (1) 的比值为
$$
             \frac{\langle z_0^k z_i^2\bar z_{h_s}^{\,k+2}\rangle}
                {(k+2)(k+1)c_r\langle z_0^k\bar z_{h_s}^{\,k}\rangle}.
$$
单枚普通标记已有[删行估计 (1)](coefficient.md#一个带号方向)。这里两根新腿必须落在同一点，直接在单枚标记的绝对误差上除以 $c_r$ 不够。

## 只需两枚远腿的矩

取内尺度的光滑非负磁窗 $U=[u]_r$，$u$ 为包住 $\operatorname{supp}v$ 的径向厚壳，$G*u=1$ 于该支撑的邻域，$G(x)=|x|^{-1}$。下文的整盒 $B$ 选得足够大，所有内窗均紧支在 $B^\circ$。令 $n$ 固定，$i_1,\ldots,i_n$ 独立服从 $\pi$，$e_a\in\{1,2\}$，$d=\sum e_a,\ l=\#\{a:e_a=2\}$。考虑次数为 $d$ 的多项式
$$
         F(t)=c_r^{-l}\left\langle
             \prod_{a=1}^n z_{I_{i_a}}^{e_a}
                              e^{\bar z_U+t\bar z_W}\right\rangle .
$$
用 $\mathbb E_\pi$ 表对点表的平均。有
$$
        \mathbb E_\pi[t^j]F(t)\longrightarrow\binom dj ,
                                \qquad 0\le j\le\min(2,d).          \tag{2}
$$
说明所用的矩极限。取实色 $\mathbf X_i=\sqrt2\,s_i$，$\xi=e_1+\mathrm i e_2$，$\mathbf X$ 为内尺度的 $N$ 轴磁高斯场，$Z=\xi\cdot\mathbf X/\sqrt2$。真空下
$$
          \sum_i\pi_i z_{I_i}\ \to Z(v),\qquad
          \sum_i\pi_i z_{I_i}^2/c_r\ \to {:Z^2:}(v)
$$
与一切固定内磁窗共同按固定矩收敛。第一项就是普通磁窗，第二项是[张量点分裂](../arrival/project.md#结论)中 $D(v)$ 对 $\xi\xi^{\mathsf T}$ 的缩并乘 $(1+o(1))b_r/(g_r c_r)$。用[二荷余核消失](../plateau/selector.md)和[固定阶矩界](../arrival/remote.md#任意固定数目的同号远腿)即可。加一枚 $\bar z_W$ 时由[整盒磁预测 (1)](../arrival/flux.md#两个远端可分别取真实预测)，在极限中等价于乘 $\bar Z_m=\bar\xi\cdot\mathbf m/\sqrt2$，其中 $\mathbf m$ 是盒容量预测。这里其余乘积在二阶范数中有界，故能用强预测。

加两枚 $\bar z_W$ 时，等价于乘 $\bar Z_m^2$。对有界特征函数这是[双远端无迹预测 (3)](../arrival/square.md#结论)，取外腿矩阵 $S=\bar\xi\bar\xi^{\mathsf T}/2$。从有界读数到混合矩只需[两类余图的微分式 (3)](../arrival/mixed.md#将有界读数微分回有限阶)的小推广。以下给出细节以免对有号测度直接取无界矩。

先令 $S,T$ 为任意实对称无迹矩阵，$T$ 作用于唯一一份张量窗 $v$。在该文 (3) 中，直接外桥上的颜色因子改成
$$
                      \operatorname{tr}\big(S(e^{u' L T}-I)\big).
$$
接到两枚内磁源的两条桥上，若磁源分量分别为 $a,b$，则颜色因子改成
$$
                  (e^{u' L_1 T} S e^{u' L_2 T})_{ab},
$$
按 $a,b$ 求和，所用内窗为 $H_a,H_b$。这是将每条桥上的线性缩并依次相乘，也可先把 $T$ 对角化再按两外腿的颜色展开。两腿均固定同一窗 $W$，不影响编号配对。直接桥项有 $\operatorname{tr} S=0$，所以在纯虚 $u'$ 下，取任意固定阶导数仍能付出至少一个 $L$，未求导时直接用 $C|u'|L$。两条接入桥的因子及导数只付固定阶时间矩。因而该页[直接外桥](../arrival/mixed.md#直接外桥)和[接入两桥](../arrival/mixed.md#接入两桥)的高矩界逐项适用，取有限差商传回任一固定 Taylor 系数。最后按矩系数对 $S,T$ 多项式延拓到复无迹对称矩阵，即可同时取上述 $S$ 和 $T=\xi\xi^{\mathsf T}$。

在极限中，每一枚正腿和 $\bar Z(u)$ 或 $\bar Z_m$ 的收缩均为一，正腿相互不能接，负腿亦然。除以 $j!(d-j)!$ 得 (2)。

## 从头三项到全部远腿

对每一份点表，$F$ 系数非负，零点全在负实轴。确实先按正腿作偏导，再固定非负反端 $U$，由[两种荷的稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)及总荷约束得到反端齐次稳定多项式。又固定 $t\ge0$，由同号 Rayleigh 逐块分出每个 $a$，
$$
                 0\le F(t)\le(1+t)^d+o(1)                        \tag{3}
$$
对点表一致。单根用 $V(I_i,U),V(I_i,W)\to1$；双根用
$$
      \frac{\langle z_{I_i}^2\bar z_{U+tW}^{\,2}\rangle}{2 c_r}
                                \longrightarrow (1+t)^2 .
$$
纯内端用[分离磁链](../tensor/apply.md#结论)和 $\alpha=1/\sqrt2$，纯外端在尺度 $s$ 作同一替换，$i/s\to0$，并用 $c_s/c_r\to1$。具体地按 $R$ 尺度的普通磁单位取 $[f]_R$，则 $\langle z_0^2\bar z_{[f]_R}^2\rangle/b_R\to 2\alpha(G*f)(0)^2$，见[固定平滑替换](../plateau/drift.md#固定平滑的反射替换)的证明。这里未把 $g_R$ 换成常数倍的 $1/R$。混合项由[单远端公式 (2)](../arrival/ratio.md#单远腿的系数)先作点平均。逐点一致性可由平移给出。取 $v$ 支撑的固定小邻域，使其与内壳保持正距。若在此邻域内将 $i$ 移动 $\epsilon r$ 以内，可用平移不变性把变化全部放在 $U,W$ 上。两窗的差分别受相同单位的非负大壳窗乘 $C\epsilon$ 支配。由[近远三点 (3)](../twoplane/regular.md#结论)，把内外端在两壳上求和，除去 $c_r$ 后的误差至多 $C'\epsilon$。故任意固定光滑位置平均的极限已给出逐点一致的极限。

由 (3) 在 $t=1$ 的上界，所有系数一致有界。取任一系数向量的分布聚点 $F_*$，几乎必有 $0\le F_*(t)\le(1+t)^d$ 于 $t\ge0$，可先用可数个非负有理数。由 (2) 在 $j=0$，必有 $F_*(0)=1$。故 $[t]F_*\le d$，再由 (2) 取等。相同地在 $d\ge2$ 时二次项必等于 $\binom d2$。实根性给
$$
            F_*(t)=\prod_{a=1}^d(1+\rho_a t),\qquad \rho_a\ge0
$$
允许补零。已知 $\sum\rho_a=d,\ \sum\rho_a^2=d$，所以每个 $\rho_a=1$。$d=1$ 时直接可见。特别得到
$$
     c_r^{-l}\left\langle
             \prod_{a=1}^n z_{I_{i_a}}^{e_a}e^{\bar z_W}
                           \right\rangle \longrightarrow 1         \tag{4}
$$
按 $\pi$ 概率及一次范数成立。这里 $n$ 任意固定，同一张表上可以同时使用所有子表与所有重数。

## 每个点先冻结一枚

对一份既有正表 $H$ 记 $\ell_H(f)=A_{H z_f}(W)/A_H(W)$，$S_H(f,f)=\ell_H(f)^2-A_{H z_f^2}(W)/A_H(W)$。空表也允许。给 $n$ 个抽到的点各固定第一枚，写
$$
        Q=\prod_{a=1}^n z_{I_{i_a}},\qquad
        f=\frac1{n c_r}\sum_{a=1}^n I_{i_a}.
$$
由 (4)，$\ell_Q(f)\to1$。在 $A_{Q z_f^2}$ 的展开中只保留两枚新增腿在不同编号上的项，用 (4) 中各有第二枚的表，得到
$$
               0\le S_Q(f,f)\le 1/n+o(1)
$$
依概率成立。现在将[删行估计 (1)](coefficient.md#一个带号方向)用于先有正表 $Q$ 的稳定多项式，再加 $P$ 的 $k$ 枚标记。Rayleigh 允许逐一撤去其余冻结点，故
$$
 \frac1n\sum_{a=1}^n
        \frac{\ell_{P z_{I_{i_a}}}(I_{i_a})}{c_r}
          \ \ge\ \ell_{PQ}(f)
          \ \ge\ \ell_Q(f)-\sqrt{k S_Q(f,f)}
          \ \ge\ 1-\sqrt{k/n}-o(1).
$$
左端的每一项又至多 $\ell_{z_{I_i}}(I_i)/c_r=1+o(1)$，对 $i$ 一致。先取平均再令 $n\to\infty$，得 $\ell_{P z_{I_i}}(I_i)/c_r\to1$ 于 $\pi$ 的一次范数，且对 $P$ 一致。所有分母可在充分大的有限连通图计算后取限，正窗非零时固定有限标签的分母严格正。

同样 $\ell_P(I_i)\to1$ 于 $\pi$ 的一次范数。这里直接对 $p=\sum\pi_i I_i$ 用删行估计及 $S_W(p,p)\to0$，后者由[双远端质量 (2)](../arrival/square.md#结论)，并用 $0\le\ell_P(I_i)\le V(I_i,W)=1+o(1)$。两式相乘即为 (1)。
