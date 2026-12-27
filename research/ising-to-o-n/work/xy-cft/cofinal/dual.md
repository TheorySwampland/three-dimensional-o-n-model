# 在真实边缘的四分之一次幂上读取一阶差

**研究推导，待复核。** 取[正距反向小概率估计](reverse.md)中的两端代数 $M,N$，记 $f$ 为联合态，$g=f_M\otimes f_N$。允许[真空的补片选择](../membrane/effect.md#同一枚补片选择)，此时 $g$ 总指选择以后新的边缘之积。若在上层取单位盘内的整个几何，则每个正距子片对也可沿用同样的选择。此处 $f,g$ 在空间张量积上忠实，记 $g$ 的标准向量为 $\xi_g$。$\sigma$ 为同一张量积上任意第三个正规态。

## 结论

令 $\ell=\sigma-f$。测量
$$
      d=\sup_{X\ne0}
          \frac{|\ell(X)|}{j_g(X)},\qquad
     j_g(X)=\|\Delta_g^{1/4}X\xi_g\|.
$$
上确界可只用代数张量积。这是由于 $j_g(X)$ 至多为 $\|X\xi_g\|$ 与 $\|X^*\xi_g\|$ 的几何平均，任意联合算子可有界强星逼近。对自伴 $X$，$j_g(X)\le\|X\xi_g\|$。$d<\infty$ 时令 $z_\ell$ 为 $g$ 的自伴真空向量实闭包上 $\ell(X)$ 的实 Riesz 代表，$\|z_\ell\|\le d$。

取 $0<\beta<1/6$。当 $0<d\le1/2$，
$$
 \boxed{\begin{aligned}
      I_\sigma(M:N)-I_f(M:N)
           &=\operatorname{Re}\langle z_\ell, H_{f,g}\rangle
                    +O\!\left(d\,e^{-c(\log(1/d))^\beta}\right),\\
      H_{f,g}&=(\log\Delta_{f,g})\,\xi_g,\qquad
                   \|H_{f,g}\|\le C .
      \end{aligned}}                                                \tag{1}
$$
特别允许两边缘变化。$H_{f,g}$ 在**独立乘积**的表示中，与[在联合真空上的一阶向量](score.md)所在的表示不同。常数对每份固定正距几何及所有场一致，补片选择要求联合态与联合真空之比在固定正的上下界之间。

## 先在任意有限输出计算

取两端到有限矩阵试验的读数，Heisenberg 方向合成一份保幺完全正映射 $\Phi$，以 $f_*,g_*,\sigma_*$ 记三份输出。由[两边 Schwarz 的三线式](filter.md#补片相对熵的对称估计)
$$
        j_g(\Phi(X))\le j_{g_*}(X)=\|g_*^{1/4}Xg_*^{1/4}\|_2 .
$$
在核上先压到支撑再用此式，因 $g$ 忠实，$\Phi$ 在 $g_*$ 支撑的补投影上为零，交叉块也为零。故
$\|g_*^{-1/4}(\sigma_*-f_*)g_*^{-1/4}\|_2\le d$，两侧各自边缘也同样。

有限维恒等式为
$$
   \begin{aligned}
      I_{\sigma_*}-I_{f_*}
          &=\ell(\Phi(\log f_*-\log g_*))
               + D(\sigma_*\Vert f_*)\\
          &\qquad
               -D(\sigma_{*,M}\Vert f_{*,M})
               -D(\sigma_{*,N}\Vert f_{*,N}).
   \end{aligned}
$$
第二项由[粗参考态的余项 (2)](reference.md#结论)上盖，最后两项各至多 $d^2$，用[对称二次式](filter.md#补片相对熵的对称估计)即可。读数的选择、阶数和输出最小本征值不在常数中。

## 从联合态回到独立态的对数向量

用[共同有限输出](../fixed/matrix.md#一次读数可以同时恢复任意有限份试验)，在各自边缘选取同一列 $\Phi$，使相应有限表上的元素及乘积在所给正规态上都可由输出强星逼近。取可数稠密表递增即可。则两份互信息趋于各自的真实值，包括预先未明是否有限的 $I_\sigma$。理由是直接在两份相对熵的[普通二次式 (3)](../action/information.md#相对熵二次式)中传递有限张量和，读出与参考边缘积相容，得逐参数的下界，反向由数据处理。

写 $A=\Delta_{f,g}$，$A_*=\Delta_{f_*,g_*}$。$W:X\sqrt{g_*}\mapsto\Phi(X)\xi_g$ 为收缩。对每个 $u>0$，由[标准图的配方 (3)](split.md#从独立真空的一侧逼近自然向量)有
$$
      \left\|W\frac{A_*}{A_*+u}\sqrt{g_*}
                  -\frac A{A+u}\xi_g\right\|^2
        \le\frac{Q_u(f,g)-Q_u(f_*,g_*)}{u}\longrightarrow0 .
$$
确实取到有限输出最优值的 $X$ 满足 $X\sqrt{g_*}=A_*(A_*+u)^{-1}\sqrt{g_*}$，而 $\Phi(X)$ 的二次值由 Schwarz 至少是这一最优值。末端收敛已由上一段的有限测试传递得到。

因此 $[0,\infty]$ 上任意连续函数作用于这两份向量时有相同收敛。因为常数加上述有理函数的线性包，在不同参数乘积下由部分分式封闭，重复参数用一致逼近取得，且分离点。再按[反向模谱 (4)](reverse.md#从检验转成模谱)的一致对数四次矩截断即得
$$
          \Phi(\log f_*-\log g_*)\xi_g
             =W(\log A_*)\sqrt{g_*}
                       \longrightarrow(\log A)\xi_g .
$$
由此 $H_{f,g}$ 确在自伴向量实闭包，范数统一有界。将有限维恒等式送极限得 (1)，也证明 $I_\sigma$ 有限。
