# 特殊共形流的倒序乘积可按同一份正向坐标控制

**原格研究推导，待复核。** 使用[反演对称的正转移](apex.md#同一份反演对称几何)及其正向长行。固定[慢速窗口 (1)](../activation/slow.md#结论)，记 $\gamma=\rho/2$，并用 $\eta>0$ 表该处给出的固定增益，$a(t)\le C d^{\gamma+\eta}$。这里 $a(t)$ 是实际速度，而 $a_{s,t}$ 是正乘积的分母。先取
$$
     0<x<\min(\eta/400,1/1000),\qquad
     \epsilon=x/100,\qquad A>100(\gamma+2)/x
$$
再作上游选择，要求 $K>100,\ T/S<1/128$。给定
$$
           n=\lceil x L/\log K\rceil,\qquad n\le m\le2n,\qquad
                              L=\log(\mathrm e/d).
$$
各起点、终点和下面用到的 $O(L)$ 窗口都留在慢速段内，远端深度除以 $L$ 趋于无穷。

## 移动后的几何

以原中心的物理单位 $R=\exp s$ 使用[特殊共形流 (3)](../extended/turn.md#一份有限网格)。取参数从零到一，原环中心在原点，环半径为 $R s_i$，$s_i=S K^i$，$0\le i<m$。末位置的环均靠近 $R e$，$e$ 是选定坐标单位向量。以此处最近格点为新中心，反向编号 $j=m-1-i$，取
$$
     u=s-m\log K+\log(T/S),\qquad
            u_j=u+j\log K,\qquad S e^{u_j}=R/s_i .
$$
在这组壁之间读移动后的环为 $\widetilde F_j$，作正转移 $\widetilde A_j$，仍以 $K^3$ 归一。用 $A_j=A_{u_j}$ 表**未形变、同一固定乘子**在这些壁间的转移。记
$$
             \widetilde B_{j,h}=\widetilde A_{j-1}\cdots
                       \widetilde A_h,\qquad
             B_{j,h}=B_{u_j,u_h},\qquad a_{j,h}=a_{u_j,u_h}.
$$
则有
$$
              \boxed{\qquad
                m_{u_m}(\widetilde B_{m,0}1)
                     \le C\,a_{m,0}
                         \big(|r_O^+(u)|+ d^{\gamma+x/4}\big).
                     \qquad}                                       \tag{1}
$$
特别本式没有把整段以 $K^{3m}$ 放大的上确界用在末端。

用 $z$ 表网格中一枚点，$h_z$ 为这一项的实际相对标号。新环半径单位下，位置及相对标号为
$$
  \begin{aligned}
      s_i(g_1(s_i z)-e)
         &=\frac{z-2(z\cdot e)e-e/s_i}
                         {|z|^2+2(z\cdot e)/s_i+1/s_i^2},\\
      \frac{h_z s_i^2}{d_1(s_i z)^2}
         &= \frac{h_z}{|z|^2+2(z\cdot e)/s_i+1/s_i^2}.
  \end{aligned}                                                     \tag{2}
$$
所以当 $i$ 增大时，除去垂直 $e$ 的坐标镜之外，恰为所用的反演网格，原来反演过的那一支回到原网。镜像已被群平均吸收。与未形变的每一对应位置和标号相对误差均为 $O(K^{-i})$，中心及各壁取整误差更小，因为所用最小格长的对数远大于 $L$。两套点集在每步都离内外壁有固定比例余量。

## 两种误差

令 $E_j=\widetilde A_j-A_j$。原长行取公共末端，记 $\Lambda_j=\Lambda_{u_j}$，可使 $\Lambda_0 1=r_O^+(u)$。有
$$
 \boxed{\begin{aligned}
           m_{u_{j+1}}(E_j X)&\le C K^{-i} m_{u_j}(X),\\
               |\Lambda_{j+1} E_j X|&\le
                        C K^{-i}d^{\gamma-2\epsilon}\|X\|_\infty ,
                       \qquad i=m-1-j .
 \end{aligned}}                                                     \tag{3}
$$
第一式只用网格位置的一阶差。第二式需要先定大但有限的 $p$，用 $\gamma/p<\epsilon/2$。

具体地，当 $i$ 足够大时，对应两点可以给一只共同小壁，所有四倍小盒互离，避开起壁四倍盒且在末壁以内。先给每一枚磁腿取该小壁的预测。它在 $L^p$ 中的改动为 $O_p(K^{-i})$，可在这只小壁的四倍自由盒中读取。由[首层的真格选择](../extended/dual.md#真格对称和首层的选择)及[完整外部预测 (3)](../aperture/kernel.md#完整外部预测)，一格位移在本环单位下有位置差分上盖。具体地，在后者中取固定小格片上的一阶谐波为测试，预测的一格差在半宽 $r$ 的小壁至多为 $C_p r^{-1}a_r$，$a_r$ 这里指磁单位。乘首层的定标因子，$a_r$ 恰消去至固定倍，因小壁半宽与该腿定标格长有固定比。沿 (2) 中两点之间的格路逐步相加，格点插值也用相邻两步，即得。改变点标号只需首层的标量归一，按[实际尺度微分 (1)](../extended/moving.md#结论)有对数 Lipschitz 界，费用同阶。两套点的预测还各自有共同的模上盖，可将原来的独立小壁取在共同小壁以内再预测一次。故固定多仿组合的一次改动仍有同一 $L^p$ 上盖。

在 $u_{j+1}$ 壁的四倍自由盒中，输入 $X$ 和各枚网点可分别切自由盒。由[同时切盒](../transmission/finite.md#一份真场上的多盒)，一次改动绝对值只付 $C K^{-i}m_{u_j}(X)$。这给第一式。另在上述共同小壁取预测后的两份乘子差记为 $D_j$，同一证明给
$$
             E_P[u_{\rm out}|D_j|^p]\le C_p K^{-ip},
$$
$u_{\rm out}$ 是末壁的外删密度，故其内区读数按四倍自由盒积分。由[归一长行 (1)](apex.md#将整条归一行前移)，$|\Lambda_{j+1}|\le C u_{\rm out}$ 且 $P|\Lambda_{j+1}|\le C d^{\gamma-\epsilon}$。用这一份正权作 Hölder，得
$$
   |\Lambda_{j+1}E_jX|
     \le CK^3\|X\|_\infty
                    (P|\Lambda_{j+1}|)^{1-1/p} K^{-i},
$$
证得 (3) 第二式。上述替换只在配末壁或在末壁作条件预测时用，不对原先两套不同小壁的预测差主张内部逐值估计。对 $i$ 有界的前若干原环，各项分别用原小壁及共同模界即可，放大固定常数后仍有 (3)。

## 只在倒序初段支付高度

记 $Y_j=\widetilde B_{j,0}1\ge0$，$D_0'=1$，
$$
                  D_{j+1}'=\sigma_{u_j}D_j',\qquad
                  c_j=(D_j')^{-1}\Lambda_j Y_j ,
$$
其中 $\sigma$ 是上游 (1) 的相邻分母比。$|Y_j|\le K^{3j}$。对 $0\le j<q=\lfloor m/10\rfloor$，由长行相容和 (3) 的第二式，
$$
    |c_{j+1}-c_j|
         \le C\,2^{j+1} K^{3j-(m-1-j)} d^{\gamma-2\epsilon}.
$$
和至多 $C K^{-m/2}d^{\gamma-2\epsilon}\le C d^{\gamma+x/4}$。所以这一段的全部 $c_j$ 都由 $|r_O^+(u)|+C d^{\gamma+x/4}$ 上盖。

令 $g_j=m_{u_j}(Y_j)/D_j'$。按[正向一次 (3)](apex.md#正向一次)及本页 (3) 第一式，
$$
      g_{j+1}\le(2K^{-A}+ C K^{-(m-1-j)}) g_j+C|c_j|.
$$
在上述初段第二份系数最终小于 $K^{-A}$，因为 $A,K$ 均已固定，$m\to\infty$。故
$$
                g_q\le C\big(|r_O^+(u)|+d^{\gamma+x/4}\big)
                           +(3 K^{-A})^q .
$$
末项可吸收，按 $Ax>100(\gamma+2)$。这里使用正输入，形变不必保持整个有限群的对称。初段至此已将原输入一在正步下的增长余项压下。

在 $q\le j<m$ 只用 (3) 第一式。未形变的每段 $B_{j,h}$ 以 $D_j'/D_h'$ 归一后在整个 $m$ 空间的范数至多共同的 $C$，见[正乘积 (2)](apex.md#将整条归一行前移)。将 $\widetilde A_j=A_j+E_j$ 逐次展开，先固定插入误差的位置，再对空段取此范数。每处误差只多付 $C'K^{-(m-1-j)}$，因 $D_j'/D_{j+1}'\le2$，故
$$
       \frac{D_q'}{D_m'}\|\widetilde B_{m,q}\|_{m_{u_q}\to m_{u_m}}
                   \le C\prod_{j=q}^{m-1}
                       (1+C'K^{-(m-1-j)})\le C'' .
$$
于是 $m_{u_m}(\widetilde B_{m,0}1)\le C''D_m' g_q$。再由 $D_m'\asymp a_{m,0}$ 得 (1)。在末段无需方位误差很小，只有在初段把几何衰减同高度相乘时才用到倒序。
