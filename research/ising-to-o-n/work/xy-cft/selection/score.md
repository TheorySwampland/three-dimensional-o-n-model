# 分区乘积方向上的互信息一阶式和整环相消

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$，取任一方差单位磁聚点的[物理网](../cofinal/intrinsic.md)。本页在[有隙互信息的物理一阶向量](../cofinal/score.md)上计算一阶配对。先得到一份**只含完整模生成元**的公式，继而同时消去[开缝试验](../cofinal/cut.md)的辅助边和[回路](../cofinal/loop.md)的中间边。不要求每个向量在模对数的绝对矩域。只有应用到[圆盘的一阶形变](direction.md)时才使用伸缩不动性。

## 一份交叉读数

在有循环分离真空 $\Omega$ 的代数 $W$ 上记
$$
                 K_W=-\log\Delta_{W,\Omega},\qquad
                 \sigma_t^W(Z)=e^{-itK_W}Z e^{itK_W}.
$$
对 $X=Y Z$，$Y\in W',\ Z\in W$ 为有界自伴算子，定义
$$
          b_W(X)=i\langle Y\Omega,K_W Z\Omega\rangle
             =-\left.\frac d{dt}\omega(Y\sigma_t^W(Z))\right|_{t=0}.
                                                                    \tag{1}
$$
内积取第二槽线性。这里 $X$ 总带有该切分的因子分解；对有限实线性组合直接按项相加。该值为实数，$b_{W'}(X)=b_W(X)$，$\lvert b_W(X)\rvert\le C\|Y\|\|Z\|$。若全在一侧则为零。

事实上设 $E$ 是 $K_W$ 的谱测度。由 Tomita 图的两侧公式
$$
       \|e^{-K_W/2} Z\Omega\|\le\|Z\|,\qquad
       \|e^{K_W/2} Y\Omega\|\le\|Y\|,
$$
得
$$
      \int e^{|\lambda|/2}
         \big|d\langle Y\Omega,E(\lambda) Z\Omega\rangle\big|
                       \le 2\|Y\|\|Z\| .                            \tag{2}
$$
正半轴用第一槽加权，负半轴用第二槽加权。故可直接读取交叉矩阵元，实值由 $\sigma_t^W(Z)$ 对实 $t$ 同 $Y$ 对易得出。互补性用 $K_{W'}=-K_W$。若模酉逐个实时间强收敛，且两槽的向量收敛，保持这样的内外支撑及共同范数界，则 $b_W$ 也收敛。可对紧谱上的光滑函数先用 Fourier 反演，再由 (2) 去尾。

## 两片正离时的三个完整模读数

取正离的两片 $A,B$ 和 $T=A\vee B$。采用[正规乘积表示及物理读数](../cofinal/experiment.md)和[一阶向量的条件](../cofinal/score.md#同一线性读数)。区域有公共非空开补，均在真空上标准。写 $\mathcal I=I(A:B)$，$G$ 是该处 (1) 的向量。给
$$
          X=Y Z_A Z_B,\quad
           Y\in T',\quad Z_A\in A,\quad Z_B\in B
$$
三份有界自伴算子，则
$$
 \boxed{\quad
       2\operatorname{Re}\langle G,iX\Omega\rangle
                         = b_A(X)+b_B(X)-b_T(X).
       \quad}                                                       \tag{3}
$$
例如 $b_A$ 取 $Z=Z_A$、外部为 $Y Z_B$。只用 $\Omega$ 的矩阵元。在实际纯化作一次扰动时，$iX\Omega$ 的真空平行部分对左端无贡献。

### 从预解向量到余循环

把两片上的乘积态写作 $\pi=\omega_A\otimes\omega_B$，视为 $T$ 上忠实正规态。这里只用因子的正规分裂，因正距区的张量积表示正规且忠实。令 $\Delta_{\pi,\omega}$ 为相对模算子，则
$$
      \xi=G+\mathcal I\Omega=-\log\Delta_{\pi,\omega}\,\Omega .
$$
确实按[二次式 (3)](../action/information.md#相对熵二次式)的图投影，在[预解读数](../cofinal/score.md#同一份预解读数)中 $R_s=(1+e^s\Delta_{\pi,\omega})^{-1}\Omega$。该投影的第二槽可用任一乘积态向量实现，图范数只读 $\pi$。把该文的向量积分先截在有限区间，按谱演算再用该文的两端尾界取极限，即得上式。尤其 $\Omega$ 在这个相对模对数的算子域中。

用 Connes 余循环的[相对模表示 (18)](https://arxiv.org/pdf/2501.03849#page=7)，记
$$
      u_t=(D\pi:D\omega)_t
                 =\Delta_{\pi,\omega}^{it}\Delta_{T,\Omega}^{-it}
                 \in T .
$$
有 $u_t\Omega=\Omega-it\xi+o(t)$，由酉性与强连续性也有 $u_t^*\Omega=\Omega+it\xi+o(t)$。相对模群在 $T$ 上实现 $\pi$ 的模自同构，故对 $Z=Z_A Z_B$ 有
$$
              u_t\sigma_t^T(Z)=
                    \sigma_t^A(Z_A)\sigma_t^B(Z_B)\,u_t .          \tag{4}
$$

### 只对交叉矩阵元求导

把 (4) 写成 $[u_t,Z]$ 等于右边的乘积模运动减 $Z$ 后再乘 $u_t$，再减 $u_t(\sigma_t^T(Z)-Z)$。左乘 $Y$ 取期望，左端除以 $t$ 趋于
$$
       -i\big(\langle\xi,X\Omega\rangle-\langle X\Omega,\xi\rangle\big)
                     =2\operatorname{Im}\langle G,X\Omega\rangle .
$$
右端两处额外乘的 $u_t$ 均可用一代替，误差 $o(t)$。第一处用 $(u_t-1)\Omega=O(t)$，第二处把 $Y$ 与 $u_t$ 交换后用 $(u_t^*-1)\Omega=O(t)$。余下向量差均由强连续性趋零。

对乘积模运动先只动 $A$ 侧，另一侧暂留 $\sigma_t^B(Z_B)$。由 (2)，在 $A$ 侧作一次 Taylor 展开余项 $O(t^2)$，常数对所留的算子只用其范数。一阶系数中可将 $\sigma_t^B(Z_B)$ 换回 $Z_B$，仍由 (2) 及强连续性。再对 $B$ 侧展开即可。所得右端一次系数是
$-b_A(X)-b_B(X)+b_T(X)$。因
$2\operatorname{Re}\langle G,iX\Omega\rangle=-2\operatorname{Im}\langle G,X\Omega\rangle$，这就证明 (3)。这一推导没有在两个无限熵上单独使用迹导数。

## 让开缝消失

取[有隙变化的固定切口](../cofinal/cut.md#一张固定的切口)，$D$ 是共同条件片，$A,B$ 是两个增量，$A_0=B_0=\varnothing,\ A_1=A,\ B_1=B$。缝半宽 $s>0$，两侧余片 $K_s,L_s$。写
$$
       G_s=\sum_{j,l=0}^1(-1)^{j+l}
                         G(A_jK_s:B_lL_s).
$$
对有限个区域的共同细分，每格取一份支在该格严格内部的有界自伴算子，$X$ 为这些算子的乘积。此处细分包括缝的中心线两边，但不用包括每个 $s$ 的缝边。各紧支撑不碰中心线，因此当 $s$ 足够小时，$X$ 有 (3) 所需的每份分解。则
$$
 \boxed{\qquad
    \lim_{s\downarrow0}2\operatorname{Re}\langle G_s,iX\Omega\rangle
          =b_{DA}(X)+b_{DB}(X)-b_D(X)-b_{DAB}(X).
       \qquad}                                                      \tag{5}
$$
确实 (3) 的两份单边项分别在另一下标上相消。剩下的 $A_jK_s B_lL_s$ 随缝收窄递增，其代数生成 $A_j D B_l$，由[物理去弧](../cofinal/conditional.md#平面曲线的拼合)。用[递增穷竭的模酉](../fixed/ceiling.md#有界带下的连续性)及 (2) 取极限即可。各处即使在相接的端帽留有尖端，也只需缝两侧及拼回后的区域给出所列标准代数。

(5) 是先在固定乘积方向上取配对，再去缝。它没有使用 $G_s$ 在整个空间中的范数收敛，亦没有要求任意跨场方向能在缩缝前用同一份乘积逼近。

## 整环上只剩真圆和两种短管

取[离散回路 (1)、(2)](../cofinal/loop.md#整数个弧长)的固定 $h=\pi/(8n)$、$M=16n$、$D_R,Z_X,T_{j,l}$。下式为免与外盘半径 $X$ 混淆，将测试乘积记作 $V$。对 (2) 右边出现的每项普通信息取 $G$，每项条件信息按上节取 $G_s$，保留全部权重，记合成的向量为 $\mathcal G_{h,s}$。固定标签和放置，只需用有限条截线。在全部图形及截线的共同细分中取上述乘积。则
$$
  \boxed{\quad
     \lim_{s\downarrow0}
           2\operatorname{Re}\langle \mathcal G_{h,s},iV\Omega\rangle
        = b_{D_R}(V)+b_{Z_X}(V)
                 -\sum_{j=0}^{M-1}
                       [b_{T_{j,2}}(V)-b_{T_{j,1}}(V)] .
      \quad}                                                        \tag{6}
$$
这是 (3)、(5) 的逐项相加。[离散回路](../cofinal/loop.md)的计数恒等式只用展开信息、相同区域相消及互补换侧。对 $b$ 同样适用，因为 (1) 已给出互补性。各项均由 (2) 上盖，故若先选定一张共同的有限测试表、允许标签变化而各支撑对几乎处处标签都满足同样的分区要求，也可在固定 $h$ 对标签积分。不得只由几何点几乎处处不碰边界就推断一只固定正半径的测试盒也满足要求。

(6) 有一项局部简化。若某个 $j$ 下每个测试支撑在 $T_{j,1},T_{j,2}$ 中的归属相同，则右端那份差恰为
$$
             i\langle V_{\rm 外}\Omega,
                          [K(T_{j,2})-K(T_{j,1})]V_{\rm 内}\Omega\rangle .
$$
这时在[连续径向形变 (8)](direction.md#直管和弧管的同一阶)的探针范围内可用真实圆盘的一阶模形式。若有支撑在两管间改变归属，(6) 仍成立，不能直接用相同两槽取差。特别只在盘内和外盘以外给测试时，所有弧管项均为零。以上均是物理算子方向上真实一阶量的识别，尚未证明跨两个共形不动场的割线在这些方向上有统一的小余量。
