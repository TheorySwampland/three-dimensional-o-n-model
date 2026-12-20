# 中央垂边的得分与柱长二阶差分

在[指定位置的判据](propagate.md)及[内区位置计数](sparse.md)的设定下，单独研究给定中央接缝。在接缝两侧采用等强度的高斯中介，会出现三个实际自由柱的精确几何平均。其代价是柱长对数配分的二阶差分。以下不对一般正传递算子作结论，构造用到了球面层间作用的逐点高斯表示。

## 三个柱

取端距 $n=2L$，第 $L-1,L$ 层为 $X,Y$，读出
$$
 Z=\sqrt\beta(X+Y)+G
$$
其中 $G$ 是全截面标准高斯。真柱的两个半柱深度恰是 $L-1,L$。记左、右两半在给定 $Z$ 后的末层后验分别为 $P_z,Q_z$，其均值记为 $u,v$。记 $Z$ 的真实分布为 $\rho$，两半均取深度 $L-1$ 或均取深度 $L$ 时的分布为 $\rho_-,\rho_+$。后两种记录中两层的条件律分别是 $P_z\otimes P_z$ 和 $Q_z\otimes Q_z$。

以标准高斯为共同参考，令 $p(z),q(z)$ 为从两侧来的未归一化末层权，见[连续中介](fold.md#连续的高斯中介)。三密度为
$$
 \rho_-=\frac{p^2}{Z_{n-1}},\qquad
 \rho=\frac{pq}{Z_n},\qquad
 \rho_+=\frac{q^2}{Z_{n+1}}.
$$
因此记 $P_l^{\rm col}=\log Z_l$，有
$$
 \boxed{\quad
 D(\rho\Vert\rho_-)+D(\rho\Vert\rho_+)
   =P_{n-1}^{\rm col}+P_{n+1}^{\rm col}-2P_n^{\rm col}=:\delta_n .
 \quad}                                                                \tag{1}
$$
两个方向的二阶 Rényi 散度 $D_2(\rho\Vert\rho_\pm)$ 也都等于 $\delta_n$。这里始终保持**横截面不变**。以下用 $D_\pm$ 表示 (1) 中两项。若 $\xi$ 在 $\rho_\pm$ 下满足 $\log\mathbb E e^{t\xi}\le \sigma^2t^2/2$ 对全部实数 $t$ 成立，则
$$
 |\mathbb E_\rho \xi|\le \sigma\sqrt{2D_\pm}.                            \tag{2}
$$
这是相对熵变分界再优化 $t$ 的结果。

## 平方差的横截面总量

定义 $b_i=\mathbb E_\rho|u_i-v_i|^2$。则
$$
 \boxed{\qquad
      \sum_{i\in B} b_i^2\le 4\delta_n/\beta .
 \qquad}                                                               \tag{3}
$$
给定实权 $w_i$，在两短半柱的模型中，量 $\sum_i w_i G_i\cdot X_i$ 条件于实际自旋时就是方差 $\sum_i w_i^2$ 的中心高斯。因此对 $Z$ 取条件平均后，以下函数仍有同参数的次高斯界
$$
 \xi_-(z)=\sum_i w_i[z_i\cdot u_i-\sqrt\beta(1+|u_i|^2)].
$$
真柱中同一高斯量的期望为零，条件公式只需把 $|u_i|^2$ 换成 $u_i\cdot v_i$。故
$$
 \mathbb E_\rho\xi_-=\sqrt\beta\sum_i w_i\mathbb E_\rho
                             [u_i\cdot(v_i-u_i)] .
$$
在两长半柱的模型中用 $G_i\cdot Y_i$ 得到 $\xi_+$，公式中交换 $u,v$。两式相加，再用 (1)–(2)，
$$
 \sqrt\beta\left|\sum_i w_i b_i\right|
 \le \|w\|_2(\sqrt{2D_-}+\sqrt{2D_+})
 \le2\|w\|_2\sqrt{\delta_n}.
$$
取 $w_i=b_i$ 即得 (3)。因此由[单点紧致性](sparse.md#从指定位置的相对熵到后验均值)，
$$
 \#\{i:E_{L-1,i}\ge\epsilon\}\le C_{\epsilon,N,\beta}\,\delta_n.
\tag{4}
$$
[自由端估计](../ising-ii/center.md#结论)及 $q_j$ 凸且不增给 $\delta_n\le C A n^{-2}\log^2(2n)$。三维各边同阶时，(4) 给 $O(\log^2 n)$ 个位置，优于只用[整段计数](sparse.md)所得的四次对数。

## 真实两层的反对称矩

在截面上任选一组互不相交的小窗 $S_i$。可取任意实向量 $t_i$，每个支在 $S_i$，$\sup_i\|t_i\|\le T$。令 $g_i(x)=e^{\mathrm i t_i\cdot x}$，$F_i$ 为整层上的任意复值可测函数且 $\|F_i\|_\infty\le1$。记 $\widehat F_{i,P}(z)=P_z(F_i)$，其它条件平均类似。则有
$$
 \sum_i\left|\mathbb E_\rho\big[
       \widehat F_{i,P}(\widehat g_{i,Q}-\widehat g_{i,P})\big]\right|^2
 \le C_{T,\beta}D_- .                                                  \tag{5}
$$
其中 $F_i$ 的支撑可以彼此重叠，也不必与 $S_i$ 分开。交换 $P,Q$ 时右侧用 $D_+$。

事实上，置 $c_i=e^{-\|t_i\|^2/(2\beta)}$。取任意复权 $a_i$，考虑
$$
 \sum_i a_i F_i(X)
 \left(e^{\mathrm i t_i\cdot(Z/\sqrt\beta-X)}
                       -c_i g_i(Y)\right).
$$
给定自旋后各项中心化且独立，因为只用相应小窗的高斯，取实部时每一项绝对值至多 $2|a_i|$。故实部的次高斯参数平方至多 $4\sum|a_i|^2$，由凸性比较同范围内两端点的中心两点分布即可。短短模型下条件于 $Z$ 后仍有此界。在真柱中各项的期望也为零。两个模型中对 $Z$ 条件化时，第一项完全相同，因两边都只用 $P_z$。第二项恰差一个 $\widehat F_{i,P}(\widehat g_{i,Q}-\widehat g_{i,P})$ 乘 $c_i$。应用 (2) 并取复权的上确界，因 $c_i$ 一致离开零，即证 (5)。

特别地，若 $F_i$ 也是支在 $S_i$ 的同种平面波，则
$$
 \boxed{\quad
 \sum_i \left|\mathbb E_{\mu_n}
  [F_i(X)g_i(Y)-F_i(Y)g_i(X)]\right|^2
 \le C_{T,\beta}\min(D_-,D_+).
 \quad}                                                                \tag{6}
$$
把同一个 $\widehat F_{i,P}\widehat g_{i,P}$ 加减一次，分别对两项用 (5)，再用交换两半的版本即得。对固定形状小窗上的连续测试 $H$，以两层平面波乘积的有限线性组合一致逼近，再把全部平移分成有界多个不交窗族。由 (6)，对每个固定 $\epsilon>0$，中央两层上
$$
 \left|\mathbb E_{\mu_n}[H_i(X,Y)-H_i(Y,X)]\right|\ge\epsilon
$$
的位置数至多 $C_{H,\epsilon,\beta}\min(D_-,D_+)$。这直接给出物理读数的结论，无需对同一位置的高斯后验作估计。

## 适用范围

上述计算适用于同一横截面上深度不等的任意两份半柱。若深度分别为 $k,\ell$，则 (1) 右侧改成
$P_{2k+1}^{\rm col}+P_{2\ell+1}^{\rm col}-2P_{k+\ell+1}^{\rm col}$。
在指定中心，(3) 只给平方和，(6) 也允许少数固定位置的缺口。还没有证明这些位置不能包含原点。

## 从中央一层到所有层的可观测部分

仍用端距 $n$，现令 $k$ 任意。回到[$D_k$ 的记号](fold.md#加长一个端点)，$P$ 为短柱，$Q$ 为左端外加一层后的柱，所读位置按右端对齐。令 $X,Y$ 为短柱第 $k,k+1$ 层。中介仍是 $Z=\sqrt\beta(X+Y)+G$。记
$$
 d_i(Z)=\mathbb E_P[X_i\mid Z]-\mathbb E_Q[X_i\mid Z].
$$
对任意固定 $Y$，从两种柱抽取 $Z$ 时的条件相对熵记为 $J(Y)$。则
$$
 \boxed{\qquad
 \sum_i\left|\mathbb E_P[d_i(Z)\mid Y]\right|^2
 \le \frac{2}{\beta}\,J(Y),\qquad
 \mathbb E_P J(Y)\le D_k-D_{k+1}.
 \qquad}                                                             \tag{7}
$$
条件熵的上界来自数据处理。确实，给定 $X$ 后，$Y,Z$ 的条件核相同，再对 $(Y,Z)$ 使用链式法则即可。第一式在 $Y$ 给定后成立。任取单位范数截面向量 $w$，在长柱中对 $G\cdot w$ 条件于 $Y,Z$ 取平均，得到
$$
 \left[Z-\sqrt\beta Y-\sqrt\beta\,\mathbb E_Q[X\mid Z]\right]\cdot w .
$$
右式在 $Q$ 的 $Y$ 条件律中为单位次高斯，因为给定 $Z$ 后 $X,Y$ 独立，原噪声又与 $Y$ 独立。在 $P$ 的相同 $Y$ 条件律中取平均恰得 $\sqrt\beta\,w\cdot\mathbb E_P[d(Z)\mid Y]$，由 (2) 及对偶即得 (7)。

因此各边同阶时，有一个真正的三维平方和界
$$
 \sum_{k=\lfloor\epsilon n\rfloor}^{n-1}
 \sum_{i\in B}\mathbb E_P\left|\mathbb E_P[d_i(Z)\mid Y]\right|^2
       \le C_{\epsilon,N,\beta}\log^2(2n).
\tag{8}
$$
[整段相对熵](fold.md#加长一个端点)在此只用了一次。这里的内条件均值保留了可从右侧**整层**实际自旋看见的部分，(8) 不直接控制未作这一条件期望的误差。

可进一步指定任意依次读取中介的规则。对置换 $\pi$，以 $\mathcal F_j$ 表示给定 $Y$ 和前 $j-1$ 个中介的位置及取值，令 $i=\pi(j)$。则
$$
 \sum_j\mathbb E_P
   \left|\mathbb E_P[d_{\pi(j)}(Z)\mid\mathcal F_j]\right|^2
       \le \frac2\beta (D_k-D_{k+1}).                                  \tag{9}
$$
甚至允许下一个位置由先前记录决定，只需规则在两律下相同且不重复读取。确实，对 $\mathcal F_j$ 中已知的任意单位向量 $w_j$，所选点的 $w_j\cdot G_{\pi(j)}$ 在 $Q$ 下仍是独立于此前数据的标准高斯，给定 $Y$ 和全部 $Z$ 后的均值由上式逐点取出。如果只用这句话逐点比较会重复支付全部相对熵。应将这些标量先乘以任意已知向量的长度，再在 $Q$ 下用高斯指数鞅。具体地，取有界 $\mathcal F_j$ 可测向量 $v_j$，则
$$
\mathbb E_Q\left[\exp\left(
  \sum_j v_j\cdot G_{\pi(j)}-\tfrac12\sum_j|v_j|^2
               \right)\,\middle|\,Y\right]=1 ,
$$
左边的记号表示先给定 $Y$ 再取条件期望。把指数中的变量对 $Y,Z$ 条件平均，以 Jensen、相对熵变分界得
$$
 \mathbb E_P\left[\sqrt\beta\sum_j v_j\cdot d_{\pi(j)}(Z)
    -\tfrac12\sum_j|v_j|^2\,\middle|\,Y\right]\le J(Y).
$$
取 $v_j=\sqrt\beta\,\mathbb E_P[d_{\pi(j)}(Z)\mid\mathcal F_j]$ 即得 (9)。同理用 (5) 的有界平面波差代替线性高斯量，可对不交小窗上的固定平面波取得只差常数的版本。

这里的次序可随先前数据改变，但不能在选择下一个位置前读取该处的中介噪声。

## 二值自旋

本页的高斯中介计算在 $N=1$ 仍逐式成立，单点先验换成等权 $\{-1,1\}$。用实参数 $t=\pi/2$ 的平面波即得到 $\mathrm i x$，乘积得到任意固定窗口的 Walsh 单项式，因此 (6) 对固定有界窗口读数的平方和可直接取上界，不必按误差阈值逼近。例如
$$
 \sum_i|\mathbb E[X_i X_{i+e}-Y_iY_{i+e}]|^2
        \le C_\beta\min(D_-,D_+)
$$
对每个固定横向格步 $e$ 成立。把横向相邻对分成两个互不相交族即可。三柱、两单侧替换以及朝中心的平移熵都只用到单位长度和正核结构。涉及柱长差分关于 $n$ 的定量上界时仍要另行提供相应的自由端估计。球面切向微分的[单点传播](propagate.md#表面传播引理)本身没有直接用于这个二值例子。
