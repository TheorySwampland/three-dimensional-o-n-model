# 对数时间层上的高斯算子与远端张量因子

**条件推导，待复核。** 取[真实转角](translate.md)的临界自由 XY 和可用尺度。令
$$
  c_a=1-M_{\min(a,R)}/M_R,\quad Y_a(f)=P^a Z_R(f),\qquad
  U_g F=L_g(F\circ\tau_g).
$$
以下算子在第零层真实 $L^2$ 空间上。任取有限多个可用的非负整数 $a,d=O(R)$，包括 $0$。沿任意子列使各 $c_a\to b_a$，$c_d\to b_d$。置 $b_0=1$。限用有限个参数时可把所有下标及其最大值放入同一表内，大小关系固定到子列。

## 极限规则

取中心高斯族 $B_s(f)$，$0\le s\le1$，
$$
 \mathbb E B_s(f)B_t(g)=\min(s,t)V(f,g),\qquad V(f,g)=\int\nabla f\cdot\nabla g .
$$
记 $\mathcal C_b$ 为条件期望到全部 $s\le b$ 的高斯变量。定义幺正算子
$$
 \mathcal U_g H(B)=e^{B_1(g)-V(g,g)}
            H\!\left((B_s(f)-2sV(f,g))_{s,f}\right).
$$
这是平移高斯律的平方根因子乘相应平移，由有限维高斯积分即可验证。取下表给出的任意固定有限乘积 $\mathcal A_R$ 与相应的 $\mathcal A$，
$$
\begin{array}{c|c}
   \text{真实整层} & \text{高斯空间}\\ \hline
   U_g &\mathcal U_g\\
   F\mapsto e^{\mathrm iY_a(f)}F
            &H\mapsto e^{\mathrm iB_{b_a}(f)}H\\
   P^d &\mathcal C_{b_d}
\end{array}
$$
用 $D$ 表其中各 $P^d$ 的指数之和。对任意有界远端预测
$$
           \Psi_R=\mathbb E[F_R\mid X_0],\qquad |F_R|\le1,
$$
其中 $F_R$ 只读时间 $[\epsilon R,CR]$、横向 $[-CR,CR]^2$ 上的真实自旋，$\epsilon,C$ 固定，$\Phi_R$ 同样定义，则
$$
 \boxed{\qquad
  \langle\Phi_R,\mathcal A_R\Psi_R\rangle
   =\langle\Phi_R,P^D\Psi_R\rangle
           \langle1,\mathcal A1\rangle_{\rm Gauss}+o(1).
 \qquad}                                                            \tag{1}
$$
误差一致于两份记录，允许 $\Phi_R,\Psi_R$ 取常数。若 $D=o(R)$，可以将右端 $P^D$ 去掉。这里未声称整个层空间都是这些向量的闭包极限。

例如在这些矩阵元中，$U_g$ 与 $e^{\mathrm iY_a(f)}$ 对换时产生因子 $\exp(-2\mathrm i b_a V(f,g))$。对于一个可用的 $d\to\infty$，若另有 $d=o(R)$，则在表中还可将 $P^d$ 换成 $\mathbf1_{[0,\lambda/d]}(-\log P)$，任意固定 $\lambda>0$，而不改变高斯算子。

## 预测与高斯量的乘积

对有限个预测量组成的向量写 $Y$，相应高斯向量写 $B$。先记下来自[多层预测](prediction.md#从条件预测到多时刻联合律)的一条强收敛。对有界连续柱函数 $H$，有
$$
          P^d H(Y)=(\mathcal C_{b_d} H)(Y)+o_{L^2}(1).              \tag{2}
$$
这里将 $\mathcal C_{b_d}H$ 写成只用时钟 $\min(b_a,b_d)$ 的柱函数，在格点上取 $Y_{\max(a,d)}$。相同时钟选用不同下标只差 $o_{L^2}(1)$。具体地，对指数函数 $H(B)=\exp(\mathrm i\sum_j B_{b_{a_j}}(f_j))$，从时间 $d$ 处的这组预测量开始，按所引文 (5)、(6) 逐次合并最小的预测距离，直到所有剩余量均可移到时间零。每个条件平方误差都趋零，因为有界且一阶误差趋零。得到的乘子为
$$
   \exp\left(-\tfrac12\sum_{i,j}
        [\min(b_{a_i},b_{a_j})-b_d]_+ V(f_i,f_j)\right),
$$
各预测量变为 $Y_{\max(a_j,d)}(f_j)$，正是 (2)。一般情形由指数函数对有限维高斯律的二阶稠密性、联合分布收敛和收缩性得到。右端可总取有界连续版本，按独立高斯增量积分即可。

对于以上远端 $\Psi_R$，任意 $d=o(R)$ 有
$$
         \|\Psi_R(X_d)-\Psi_R(X_0)\|_2=o(1).
$$
确实 $\Psi_R=P^{\lfloor\epsilon R/2\rfloor}G_R$，$\|G_R\|\le1$。用谱定理及 $\sup_{0\le x\le1}x^{2\lfloor\epsilon R/2\rfloor}(1-x^d)\le C_\epsilon d/R$ 即得。故
$$
    P^d[H(Y)\Psi_R]
        =(\mathcal C_{b_d}H)(Y)\,P^d\Psi_R+o_{L^2}(1) .              \tag{3}
$$
这在 $d=o(R)$ 下由 (2) 直接得到。若 $d\gtrsim R$，先走 $m=2^{n-b_n'}=o(R)$ 步，其中 $b_n'$ 为[可用距离](clock.md#多个可同时使用的距离)中删去的缓冲档数。此处 $c_m=o(1)$，并有同样的 (2)，证明仍然只用可用距离的估计，$m$ 及其有界倍数均在缓冲内；若应用[内盒论证](pair.md#厚度较小的内盒)，可把盒的边长改成 $2^{n-\lfloor3b_n'/2\rfloor}$，测试尺度改用 $2^{n-2b_n'}$。因此 $P^m$ 已将高斯因子变为常数。再走 $d-m$ 步得 (3)。一般距离可按子列处理。

## 真实转角和收缩

由[转角平移 (1)](translate.md)、[似然展开](prefix.md#真实角层)和[远端预测不变性](invariance.md#结论)，
$$
      U_g[H(Y)\Psi_R]
        =L_g\,H\!\left((Y_a(f)-2b_a V(f,g))_{a,f}\right)\Psi_R
                     +o_{L^2}(1).
$$
这里用 $L_g^2$ 的一致可积性提升有界误差。先将 $L_g$ 截到固定高度，因似然展开可在 $L^2$ 中换成同高度截断的 $\exp(Y_0(g)-V(g,g))$。所以本步结果可用任意所需的固定精度逼近为有界连续柱函数乘 $\Psi_R$，高斯侧用同一截断，误差同样可任意小。

每个 $P^d\Psi_R$ 仍是一个新远端预测，只将 $F_R$ 平移到更晚 $d$ 单位的时间，所需 $C$ 可以放大固定倍。因此从右至左按 (3) 及上式逐步逼近，截断误差在余下各步中不放大。最后对任意有界连续 $H$ 有
$$
   \mathbb E[\overline{\Phi_R}\Psi_R H(Y)]
      =\langle\Phi_R,\Psi_R\rangle\,\mathbb E H(B)+o(1).
$$
将两预测量移至时间 $-m$ 只付 $o(1)$，再在时间 $-m$ 给定全部过去，用 (2) 在 $b_m=0$ 时的常数结论即可。这证明 (1)。

最后对 $d=o(R)$，(3) 在 $d,2d$ 处的输出相差 $o_{L^2}(1)$。由
$$
  |\mathbf1_{[0,\lambda/d]}(E)-e^{-dE}|^2
                \le C_\lambda(e^{-dE}-e^{-2dE}),\qquad E\ge0 ,
$$
谱定理给所称谱投影替换。只要固定有限次替换，逐步收缩的证明不变。
