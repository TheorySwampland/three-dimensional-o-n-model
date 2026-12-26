# 真空小方替换整张后验协方差

**研究推导，待复核。** 继续用[双报告](extra.md)和实际零场外界。对 $L$ 的任意二进子方边长 $r$，记划分为 $\mathcal D_r$。一张表可同时用于以下所有 $r$。对于 $0<u\le1$ 记
$$
       V=\sqrt u\,X+\zeta,\qquad
           C=\operatorname{Cov}(X\mid \lambda,\sigma,V).
$$
在每块 $D\in\mathcal D_r$ 另取
$$
       C_D^0=\operatorname{Cov}(X_D\mid\lambda,V_D),\qquad
                C^{[r],0}=\bigoplus_{D\in\mathcal D_r} C_D^0 .
$$
这里的小方律是原真空边缘，计算时仅给本块报告，**连盒外自旋也不固定**。它未换成自由边界 Gibbs 律。

## 结论

在原先的随机精度上追加每块的独立强度。具体取 $m=2\log_2 L,\ n=1+\log_2 L$，对每个二进层次中每块 $D$ 各取一份 $[0,1]$ 上的独立数 $w_D$，密度 $\rho(w)=6w(1-w)$，与原有的均匀数独立。取
$$
       \lambda_i=2+\frac13 U_*+
               \frac1{3m}\sum_{j=1}^m U_{j,d_j(i)}
                    +\frac1{3n}\sum_{D\ni i} w_D .
$$
边长一时略去中项。给定新增各数后，此前的[全矩阵与远处估计 (1)](extra.md#结论)只变常数。则
$$
     \boxed{\qquad
        \mathbb E\|C-C^{[r],0}\|_{\rm HS}^2
                   \lesssim \frac{A\log^6(2L)}{u^2 r^{1/5}} .
         \qquad}                                                    \tag{1}
$$

与仅删掉不同小方间的矩阵元相比，这还要求原矩阵在同一小方的压缩不太依赖外面发生的事。证明时允许外面提供任意低互信息的标签。

## 比较两种信息

先固定一个 $D$。保留[逐位积分](extra.md#逐位积分)的 $Z_D$，即把真实两层在各点分别乘 $\sqrt\beta e^{-t},\sqrt\beta e^t$。由此到 $X_D$ 的各点矩阵有一致范数和逆界，故下文用 $Z_D$ 的协方差。给定除 $w_D$ 外全部精度数，把 $w_D=0$ 的观测作基准。以 $s=u w_D/(3n)$ 加入本块的 $Z_D$ 观测，记本块的全部资料为 $\mathcal B_s$。

另有标签 $U$，这里取 $\sigma,V_{D^c}$。给定 $Z_D$ 和这些固定精度数，$U$ 与本块的噪声及 $w_D$ 无关，因为本块的精度变化不改变外面的观测。记
$$
  m_0=\mathbb E[Z_D\mid\mathcal B_s],\qquad
  m_1=\mathbb E[Z_D\mid\mathcal B_s,U],
$$
并用 $K_0,K_1$ 记同样条件下的协方差。则
$$
     P=\mathbb E[(m_1-m_0)(m_1-m_0)^{\mathsf T}\mid\mathcal B_s]
          =K_0-\mathbb E[K_1\mid\mathcal B_s],
                      \qquad 0\preceq P\preceq K_0 .
$$
令 $d(s)=\mathbb E\operatorname{Tr}P$，期望先对已固定的精度数以外的自旋和噪声作。对 $h=u/(3n)$，
$$
      \int_0^h d(s)\,ds
          \le 2 I(Z_D;U\mid\mathcal B_0)
          \le 2 I(Z_D;U)
          \lesssim r\log^3(2r).
                                                                    \tag{2}
$$

首步是追加观测与标签互信息的导数公式，见[双报告 (2)](extra.md#逐位积分)的单参数证明；第二步用本块基准观测的条件独立；最后由[变厚隔离](wall.md#边缘变薄的隔离层)比较两层和其余各块及外界。

条件均值鞅等距及平方展开给出
$$
    \mathbb E\|K_1-K_0\|_{\rm HS}^2
       =-\frac{d}{ds} d(s)+2\mathbb E\operatorname{Tr}(K_0 P).
                                                                    \tag{3}
$$
确实 $d(s)=\mathbb E\operatorname{Tr}(K_0-K_1)$，微分取负号得两份协方差 Hilbert–Schmidt 平方期望之差，按 $P$ 的公式即为 (3)。把 $s$ 依 $\rho(s/h)/h$ 平均，因密度两端为零、导数至多 $C/h^2$，(3) 的导数项至多
$$
          C h^{-2}r\log^3(2r),\qquad
    \text{而}\quad
          \mathbb E_{w_D} d(s)\lesssim h^{-1}r\log^3(2r).
                                                                    \tag{4}
$$

## 再分一次

取二进 $\ell\asymp r^{2/5}$，在每个 $D$ 内将 $K_0$ 仅保留同一 $\ell$ 方的压缩，记作 $K_{\rm near}$，余下的为 $K_{\rm far}$。前者有逐表算子范数上界 $C\ell^2$，因为每点信号有界。恢复所有精度平均，有
$$
 \sum_{D\in\mathcal D_r}\mathbb E\|K_0\|_{\rm HS}^2
        \lesssim \frac A u,\qquad
 \sum_{D\in\mathcal D_r}\mathbb E\|K_{\rm far}\|_{\rm HS}^2
        \lesssim\frac{A\log^6(2L)}{u^2\ell}.
$$

这正是[精度表的估计](extra.md#逐位积分)在各 $D$ 上只给本块观测的版本。对每个 $D$ 仍可分别按同一个 $U_*$ 和同一组二进位精度积分。只读每个小方及其它小方的互信息时，去掉盒外资料也有同一上界。

由 $0\preceq P\preceq K_0$ 有 $\|P\|_{\rm HS}\le\|K_0\|_{\rm HS}$。故按 (4) 和 Cauchy，
$$
   \sum_D \mathbb E\operatorname{Tr}(K_0 P)
       \lesssim
           \frac{\ell^2 A\log^4(2L)}{u r}+
           \frac{A\log^3(2L)}{u^{3/2}\sqrt\ell}.
$$
将 (3) 平均后合计，再补上 $C$ 不同 $D$ 之间矩阵元的平方和，得到 (1)。

## 角速度中的替换

在[速度的中段泛函](extra.md#只留下邻近点)中取 $s_0=r^{-1/10}$，$s_1=r^{1/10}$，把矩阵换成 $C^{[r],0}$，仍以 $u=s/(1+s)$ 取值。用 $S_{L,r}^0$ 表相应平方范数除以 $A$，则
$$
       \mathbb E|\sqrt{S_L}-\sqrt{S_{L,r}^0}|^2
              \lesssim r^{-\delta/10}+
                              \frac{\log^6(2L)}{r^{1/10}} .
$$
证明同该文 (3)，只须在 $u\ge s_0/(1+s_0)$ 用 (1) 积分。现在每个矩阵都只用一块的自身观测和零场真空边缘。但与它配对的测试梯度的条件协方差还在全律上。测试本身也可依赖外界，此时小方真空的同时旋转不变性没有直接消去这个配对。
