# 过去块的两种响应及其在未来的分离时刻

**研究推导，待复核。** 用[零场逐面分割](partition.md)的 $N=3,4$、W、$K_0=0$ 及同一份试验。将 $A$ 侧过去块单独取出。对未来每枚普通点，它的响应直到点本身读完都保持原有的磁平方投影。对未来振幅点，在还隔任意固定正距时也保持原投影，但在点本身的选择时刻必须把两种响应分开。

## 记号及结论

以 $s_0$ 为固定一张面的末时刻，取光滑非负窗 $v$ 紧支于它后方严格正距。将格点写成缩放位置 $x_j=j/R$。$J\subset I$ 为固定的前方内盒，$J$ 到该面也有严格正的宏观距离。$E_A=S,\ E_B=S^c$，定义
$$
 \begin{aligned}
       D^a_j(s)&=\frac1b\operatorname{Cov}_s(H_{E_a}(v),q_j)
           =\frac1{n b^2}\sum_i v(x_i)\mathbf1_{\{i\in E_a\}}C_{ij}(s),
             \qquad a=A,B,\quad s\ge s_0,\\
       d(x)&=\frac{Npp'}4 \int v(y)G(y-x)^2\,dy,
            \qquad \pi_A=p',\quad \pi_B=p .
 \end{aligned}
$$
这里先取 $K=G^2,\ \alpha=1/\sqrt2$，如[牛顿平台](../plateau/selector.md)。仅用 $K_0=0$ 时，把 $G^2$ 换成 $K=2\alpha^2G^2$ 即可。

对 $j\in J$ 的任意一组报告停时 $\sigma_j$，满足 $s_0\le\sigma_j\le e_j$，取一根普通色 $Z$ 属于 $A$ 或 $B$，记 $Z_j^*=\sqrt{2/g}\,Z_j$。另取同色固定光滑窗 $f$ 在 $s_0$ 面后方严格正距。则
$$
 \boxed{\begin{aligned}
   &\frac1n\sum_{j\in J}\mathbb E\left|
      \operatorname{Cov}_{\sigma_j}
          (H_{E_a}(v),Z_j^*\Phi_R(f))
                      -\alpha\, t_a(Z)\int v(y)G(y-x_j)(G*f)(y)\,dy
                                                  \right|\to0,\\
   & \quad t_A(Z)=p'\mathbf1_{\{Z\in A\}},\qquad
                  t_B(Z)=-p\mathbf1_{\{Z\in B\}} .
 \end{aligned}}                                                       \tag{1}
$$
误差一致于这些停时。对任意固定 $\delta>0$，记 $s_j^\delta$ 为 $j$ 后方 $\lceil\delta R\rceil$ 面的结束时刻。只用满足 $s_j^\delta\ge s_0$ 的 $j$，则
$$
 \boxed{\qquad
      \sup_{j}\sup_{s_0\le\sigma_j\le s_j^\delta}
                    \mathbb E |D^a_j(\sigma_j)-\pi_a d(x_j)|\to0 .
       \qquad}                                                        \tag{2}
$$
在点的选择时刻，却有
$$
   \boxed{\qquad
       \frac1n\sum_{j\in J}\mathbb E\left[
           \mathbf1_{\{j\notin S\}}D^A_j(u_j)
                       +\mathbf1_{\{j\in S\}}D^B_j(u_j)\right]\to0 .
              \qquad}                                                 \tag{3}
$$
因此若 $v$ 非零且 $G$ 为牛顿核，几乎每一枚未来点都要在任意窄的末段内丢去至少一份正量级的振幅响应。这个结论与 (1) 在同一批点上成立。并不主张在 $u_j$ 的总振幅响应逐点仍接近原值。

## 联合二阶误差可以逐点送入普通腿

令 $L=L_{E_a}(v)$，$U=F_{a,R}^\epsilon(v)$，二者都在 $s_0$ 的真实过去与报告中可测，取 $\epsilon$ 充分小。令 $M=L-U$。由[逐面分割 (1)](partition.md#结论)有 $\lim_\epsilon\limsup_R\|M\|_2=0$。在 $s\ge s_0$ 时，$L$ 和 $H_{E_a}(v)$ 的条件协方差相同。

事实上对任一组 $\sigma_j\ge s_0$，即便超过 $e_j$，仍有
$$
   \frac1n\sum_{j\in J}\mathbb E\left|
       \operatorname{Cov}_{\sigma_j}(M,Z_j^*\Phi_R(f))\right|
                                             \le C_f\|M\|_2 .        \tag{4}
$$
先估不减均值的一项。逐点选择对应条件均值的符号 $\xi_j$，则左侧相应和等于
$\mathbb E[M\Phi_R(f)\Phi_R(\xi\mathbf1_J)]$。用 Cauchy 及[任意报告权的偶矩界 (2)](window.md#过去的随机磁窗)即得。再估减均值项，先取 $\mathcal M=\sup_s|\widehat M_s|$，$\|\mathcal M\|_2\le2\|M\|_2$。由角度正性
$$
    \frac1n\sum_{j\in J}
       \left|\widehat{Z_j^*\Phi_R(f)}_{\sigma_j}\right|
       \le \frac1n\sum_{j\in J}
               \widehat{Z_j^*\Phi_R(|f|)}_{\sigma_j}.
$$
右端二阶范数有界。要看清不同时刻的和，令 $V_j= Z_j^*\Phi_R(|f|)$ 在全部振幅下的条件角均值。它非负，且 $n^{-1}\sum_{j\in J}V_j$ 的二阶范数有界。对任一非负二阶测试 $W$，将右端与 $W$ 相乘取期望，至多为
$\mathbb E[(\sup_s\widehat W_s)n^{-1}\sum_j V_j]$。用 Doob 和对偶即得所需二阶界。由此证明 (4)。

对固定 $\epsilon$，$U$ 是确定的有限磁二次型。用[普通腿 (2)](../discovery/tilt/leg.md#结论)的磁词版本，其与 $Z_j^*\Phi_R(f)$ 的条件协方差到 $e_j$ 一致接近原图协方差。这里各窗可先拆成非负份，在支撑前方留固定空带后，从该空带起逐面使用普通腿证明。若已有报告进入这些窗，须先估 $s_0$ 的值。此时 $j$ 仍隔正距，将 $Z_j^*$ 换成给定真实过去的预测，所有固定阶矩有界，故整段时钟给 $O_{\epsilon}(\sqrt\tau)$ 的初值误差。随后[随机过去窗的证明](window.md#过去的随机磁窗)对过去磁词一样成立。减去均值的常数项可另计。

原图极限在 $j$ 上一致。可先对 $j$ 取小盒平均，用 W 和定窗磁矩，再由[真实预测差分 (5)](../discovery/tilt/leg.md#普通点的高阶预测和差分)去平均。高斯侧用 Wick 缩并，$j$ 与全部过去窗分离，平滑误差在 $j$ 上一致趋零。结合 (4) 得 (1)。

## 保留法向间隔时的振幅腿

到 $s_j^\delta$ 为止，可在真实自旋过去上将 $q_j/b$ 换成其预测 $V_j^\delta$。由[二荷预测 (3)](../../large-charge/tensorhardy.md#结论)及纪录，任意固定阶范数至多 $C_{\delta,r}$。故 $M$ 项在任意 $\sigma_j\le s_j^\delta$ 的条件协方差一次范数至多 $2 C_{\delta,2}\|M\|_2$。对固定 $U$ 用整段时钟于 $U V_j^\delta,\ U,\ V_j^\delta$，其二阶范数一致有界。这给出原图协方差，误差为 $O_{\delta,\epsilon}(\sqrt\tau)$。

对 $j$ 的一致极限同样可以小盒平均。预测的二阶差分上界为 $C_\delta|j-k|_1/R$，用[普通预测差分的反射论证](../discovery/tilt/leg.md#普通点的高阶预测和差分)，将单色反射向量换成二荷向量，保留一半空带后以二荷轴值界估计其范数即可。故小盒去平均的误差随盒径一致趋零。小盒平均后用[余核等式](../frequency/residual.md#等式)，再令 $\epsilon\downarrow0$。高斯侧两色独立，$F_A$ 与总振幅的协方差系数是 $\alpha^2d(p')^2/2$，$F_B$ 的系数是 $\alpha^2 e p^2/2$。此处 $d$ 在系数中指第一块维数。分离使所有平滑和去平均误差一致，得到 (2)。

## 选择时刻与终时的差

终时 $T$ 有
$$
    \mathbb E\operatorname{Cov}_T(H_S(v),H_{S^c}(w))\to0
$$
对每个固定光滑非负 $w$ 成立。确实由[联合律中的恢复](partition.md#在同一份联合律中逼近)，两份终时中心化量分别逼近 $F_A(v),F_B(w)$，两个原图磁多项式的极限独立且中心化。取 $w\ge1$ 在 $J$ 上，利用 $C_{ij}\ge0$，得到 (3) 把 $u_j$ 换成 $T$ 的结论，另一项交换两色。

把每个 $j$ 的时间从 $T$ 改为 $u_j$ 时，指示及过去块的权在 $u_j$ 均已知。用 $C_{ij}$ 的非正漂移，新增期望至多
$$
       \mathbb E\int_0^T\sum_k\lambda_k(s)
                                  c_k^{H(v)}(s)c_k^{H(w)}(s)\,ds
                                 \le C_{v,w}\tau .
$$
末式由 Cauchy 和整段时钟。两色都可如此处理，得到 (3)。若 $d(x_j)$ 有正的统一下界，(2)、(3) 与 Markov 不等式即给末段必有一份响应明显下降的陈述。
