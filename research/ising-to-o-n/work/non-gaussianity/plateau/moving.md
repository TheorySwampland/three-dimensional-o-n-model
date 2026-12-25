# 逐点变轴后的条件 Ising 图必须把一份正路径质量放在稀有事件上

**研究推导，待复核。** 在[两半空间选色](interface.md)之间加一层连续变化的实轴。该轴给出的条件符号图是铁磁 Ising，伴随一个小的有号场。只取这张图内两端直接相连、不得接场的路径时，平均质量保持原来的正值，却必须依概率趋零。此处小场指逐点模小，未得总的路径矩上界。

## 有限图

有限球面铁磁图，单位自旋，$N\ge3$。取每点已知的角 $\varphi_i$，每条边上 $|\varphi_i-\varphi_j|\le\pi/2$。用平面内的变轴
$$
  e_i=(\cos\varphi_i,\sin\varphi_i),\qquad
  n_i=(-\sin\varphi_i,\cos\varphi_i),\qquad
  s_i=(x_i e_i+y_i n_i,W_i).
$$
$W_i$ 为平面外的全部坐标。给定全体 $y,W$ 后，$x_i=\pm\sqrt{q_i}$，$q_i=1-y_i^2-|W_i|^2$。其条件图是 Ising，实际实坐标作用为
$$
        \sum_{i<j} K_{ij}x_i x_j+\sum_i h_i x_i,\qquad
        K_{ij}=J_{ij}\cos(\varphi_i-\varphi_j),\qquad
        h_i=\sum_j J_{ij}\sin(\varphi_i-\varphi_j)y_j .
$$
因此 $K\ge0$。不用假设 $h$ 的符号一致。

用非负窗 $f,g$。记
$$
       U_\varphi=2K^\circ(f,g)
$$
为[实向量场的配对路](../../continuity/real-wick.md#被标记的一条路)在上述条件模型中的质量，端点含实际半径，两端都用 $\sqrt2 x$。即在边场展开中只保留两磁端直接相接且不接场的部分。对原图用 $\Pi_{fg}$ 表同一单位的普通桥测度，$T$ 为实际时间，$V=\|\Pi_{fg}\|=2\mathbb E s^1(f)s^1(g)$。则 $U_\varphi\ge0$，且对任意非负可测读数 $\psi$，
$$
 \boxed{\qquad
   \mathbb E[U_\varphi\psi(y,W)]
       =\int d\Pi_{fg}(\gamma)\,
            \left(\prod_{ij\in\gamma}\cos(\varphi_i-\varphi_j)\right)
                            \mathbb E_{1-T}\psi(y,W) .
                \qquad}                                            \tag{1}
$$
余图仍是原 $N$ 色铁磁图，用实际平方半径 $1-T$。其 $y,W$ 提取时仍用同一组变轴，乘积逐步计数。

事实上令 $B(q)=Z_1(q;K,h)\prod_i q_i^{-1/2}$ 为当前有场 Ising 图的径向配分。给定 $y,W$，按[实际时间展开](../traceaxis/active.md#普通链的绝对时间)，$U_\varphi$ 就是对端点权、全部步列和各次停留的正时间积分，步权 $K_{ij}/2$，余图权 $\mathbf1_{T<q}B(q-T)/B(q)$。场腿只在余下部分配对，因此仍是同一份 $h$。也可把场指数展开为额外实腿后逐项作单纯形积分，固定图上以绝对值级数控制。此式直接给非负性。
乘回 $y,W$ 的密度恰消去分母 $B(q)$，连同不含 $x$ 的作用，余下 $B(q-T)$ 恢复全部 $N$ 轴余图在 $y,W$ 上的积分。这里给定实坐标后剩一轴的径向幂是 $-1/2$，含实际半径时没有其它雅可比因子。再由 $K_{ij}=J_{ij}\cos(\varphi_i-\varphi_j)$ 即得 (1)。

## 趋零的正密度

取三维最近邻、[偶周期磁化率端点](../../continuity/endpoint.md)、W 和[纯牛顿平台](selector.md)的可积纪录，固定有限整数 $N\ge3$。用[穿面端窗](interface.md#结论) $f,g$，格点磁窗单位为 $f(i/R)/(R^3\sqrt{g_R})$，$g$ 同样。采用 $Rb_R\to0$，也可用[红外单位的二荷结论](../summable/charge.md)。设 $M$ 足够大，$\epsilon>0$ 很小，固定一个紧支光滑函数 $\varphi(x)$，在 $|x|_\infty\le M$ 内满足
$$
   \varphi(x)=0\quad(x_1\ge\epsilon),\qquad
   \varphi(x)=\pi/2\quad(x_1\le-\epsilon).
$$
令 $\varphi_i=\varphi(i/R)$，在足够大的偶周期图上使用。逐点场模至多 $C_\varphi/R$，各边削弱量至多 $C_\varphi/R^2$。

对每个固定轮廓，先热力学、再格距极限，
$$
                    \mathbb E U_\varphi\longrightarrow G(f,g)>0 .
                                                                    \tag{2}
$$
但对任何固定 $0<p<1$ 有
$$
   \boxed{\qquad
      \lim_{M\to\infty}\limsup_{\epsilon\downarrow0}
           \limsup_R\limsup_{\mathrm{体积}\to\infty}
                            \mathbb E U_\varphi^p=0 .
          \qquad}                                                   \tag{3}
$$
因此可以选择 $M\uparrow\infty,\ \epsilon\downarrow0$ 的对角列，使 (2) 保持而 $U_\varphi$ 依概率趋零。场和边削弱的逐点上界中 $C_\varphi$ 允许在这条对角列上比任一预定发散量增长更慢。

为证 (2)，(1) 的乘积在零与一之间。它的一与实际值之差至多是 $C_\varphi/R^2$ 乘一座固定比例盒内的步数。按[局部度数界 (3)](../steep/coordinate.md#真时间与条件均时)，每个点的访问次数均值至多常数乘其实际时间均值。故以 $f+g$ 覆盖两端，盒内步数均值至多 $C_\varphi R^3 b_R$，用[一访时间](../polar/moment.md)即可。总损失 $O_\varphi(Rb_R)=o(1)$。

对 (3) 只读下列一份表，
$$
        q_i\quad(i_1/R\ge\epsilon),\qquad
        y_i^2\quad(i_1/R\le-\epsilon),\qquad |i/R|_\infty\le M .
$$
在原律中这两项都是固定第一轴的平方。在 (1) 的余图上正侧的 $q_i$ 给出第一轴的实际平方加 $T_i$，负侧的 $y_i^2$ 只给第一轴的实际平方。因此在 $U_\varphi$ 权下，去掉乘积以后恰好是[单面分配](interface.md#结论)取第一块为单根轴的律乘 $V$。

具体而言，任意 $\delta>0$，按[局部时间与有限个测试的逼近](interface.md#回到格点)，取充分大的固定 $M$ 及充分小的固定 $\epsilon$，可以在这张表上选事件 $E$，使原律概率及单面分配律下 $E^c$ 的概率上极限都至多 $\delta$。这是因为所用有限个测试在两侧各离面正距。继续放大 $M$ 或缩小 $\epsilon$ 可以用同一测试。由 (1) 的乘积至多一，
$$
     \mathbb E U_\varphi^p
          \le V^p\Pr(E)^{1-p}
                    +\big(\mathbb E[U_\varphi\mathbf1_{E^c}]\big)^p .
$$
末项括号至多 $V$ 乘上述分配律下 $E^c$ 的概率，得到 (3)。

## 再隐去任一根固定实轴

以上仍在三维有限图，取 $W$ 中的任一根实轴 $Z$，令 $\mathcal B$ 只保留 $y$ 和 $W$ 中除 $Z$ 以外的所有轴。则
$$
       0\le\mathbb E[U_\varphi\mid\mathcal B]
                \le 2\mathbb E[Z(f) Z(g)\mid\mathcal B] .
                                                                    \tag{4}
$$
确实在 (1) 中对 $\mathcal B$ 测试，把余图乘积换成一。以完全不动的 $Z$ 轴读取普通桥，对这份观测仍是同一余图。固定其它轴后 $Z$ 是零场 Ising，故恢复右端，条件非负也成立。特别这一条件均值有所有固定阶的一致矩界。其与右端的差在 (2) 的次序下有趋零的一次矩，从而任意固定有限次平均误差也趋零。

故发散要求同时保留对所有旁观实轴的依赖。条件图上真实的 $x(f)x(g)$ 二阶读数也始终有一致高矩，因为 $x$ 在两个端窗上各自等于固定实轴。这里的 $U_\varphi$ 是有号场下指定不接场的质量，不能将它直接换成这个真实二阶读数。只要在这列小场中给 $U_\varphi$ 任意一个严格低于一的正阶矩统一正下界，就与 (3) 冲突。
