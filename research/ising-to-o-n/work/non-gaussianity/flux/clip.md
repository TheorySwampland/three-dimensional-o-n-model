# 坐标截取后可把二阶系数改回原报告的协方差

**研究推导，待复核。** 在[光滑组](smooth.md)中取 $D=24$。外界、时刻与报告同[分量绝对值](green.md)，$A=L^2$。记 $\mathbb E_*$ 为平均真实外界后，对好组 $z$ 及其报告按原权积分，不重新归一好组质量。用 $q=q_z$，令
$$
     v=\operatorname{Proj}_{\nabla,q}JY,\quad
     M=L^4,\quad k_i=\max(-M,\min(M,v_i)),\qquad h_i=|k_i| .
$$
特别 $v$ 是每一组自身的投影。下面出现的矩阵
$$
       C=\operatorname{Cov}(X\mid Y,\sigma)=I+\nabla^2\log p
$$
始终用**未分组**的真实报告。

## 结论

记
$$
      D_0=\mathbb E_*[(v-k)^{\mathsf T}Ck],\qquad
      D_1=\mathbb E_*[k^{\mathsf T}Ck-h^{\mathsf T}Ch].
$$
则
$$
 \boxed{\quad
  A^{-1}\mathbb E_* |v|^2
   \lesssim
       \sqrt{\chi_L\log(2L)
                  \frac{L\log(2L)+(D_0)_++(D_1)_+}{A}}
                 + L^{-3} .
       \quad}                                                       \tag{1}
$$
这里的两个正部都在总平均**之后**取。若 $\chi_L\lesssim L^{1-\eta}$，例如 $N=3,4$ 的偶周期磁化率端点，则只须将这两项一致压在 $C L^{1+\eta/2}$ 内，就由[条件均值分组](../nullcone/group.md#结论)得到体增压严格幂改进。也可在 $-1\le t\le0$ 平均后计价，按[两次 Cauchy](curl.md#回到荷态)。

## 混合散度

在固定组中置 $d_i=\mathbf1_{\{|v_i|<M\}}$ 和 $\varepsilon_i=\operatorname{sgn}v_i$。由弱链式公式，
$$
         \partial_j k_i=d_i\partial_j v_i,\qquad
         \partial_j h_i=\varepsilon_i d_i \partial_j v_i.
$$
令 $B=-\nabla^2\log q$。用[散度分部](cancel.md#恒等式)的双线性版并利用 $\partial_i v_j=\partial_j v_i$，
$$
  \begin{aligned}
    \mathbb E_q(\delta_q v)(\delta_q k)
       &=\mathbb E_q\left[v^{\mathsf T}B k+
                  \sum_{i,j}\tfrac12(d_i+d_j)(\partial_i v_j)^2\right],\\
    \mathbb E_q(\delta_q k)^2
       &=\mathbb E_q\left[k^{\mathsf T}B k+
                  \sum_{i,j}d_i d_j(\partial_i v_j)^2\right],\\
    \mathbb E_q(\delta_q h)^2
       &=\mathbb E_q\left[h^{\mathsf T}B h+
            \sum_{i,j}\varepsilon_i\varepsilon_j d_i d_j
                                             (\partial_i v_j)^2\right].
  \end{aligned}                                                      \tag{2}
$$
三式中混合导数平方前的系数逐行不增。第一行中 $\delta_q v=\delta_q JY$，这是已知均方的量。将第二、三行分别与其上一行比较，再用 $v^{\mathsf T} k\ge |k|^2=|h|^2$，得到
$$
  \begin{aligned}
     \mathbb E_*(\delta_q k)^2
          &\le \mathbb E_*[(\delta_q JY)(\delta_q k)]+D_0+O(L^{-6}),\\
     \mathbb E_*(\delta_q h)^2
          &\le \mathbb E_*(\delta_q k)^2+D_1+O(L^{-6}).
  \end{aligned}
$$

误差来自 $B$ 换成 $I-C$。这是 (2) 中混合式的用途，因为每项总有一因子是 $k$ 或 $h$，其模逐表至多 $C L^5$。另一因子有二次均值至多 $C L^2$，而 $\nabla^2\log(q/p)$ 的 Hilbert–Schmidt 范数平方平均至多 $C L^{-24}$。三者相乘用 Cauchy 即是所列误差。若一开始就出现两份未截的 $v$，无法作此比较。

现在按[光滑组角得分](smooth.md#结论)有 $\mathbb E_*|\delta_q JY|^2\lesssim L\log(2L)$。在第一式用 Cauchy 并吸收一半左端，得到
$$
         \mathbb E_*|\delta_q h|^2
              \lesssim L\log(2L)+(D_0)_++(D_1)_+ .
$$
若需要，可在 $D_0$ 里再扣
$$
     \mathbb E_*\left[
       (v-k)^{\mathsf T}k+
       \sum_{i,j}\left(\tfrac12(d_i+d_j)-d_i d_j\right)
                                          (\partial_i v_j)^2\right],
$$
在 $D_1$ 里再扣 $\mathbb E_*\sum_{i,j}(1-\varepsilon_i\varepsilon_j)d_i d_j(\partial_i v_j)^2$。这正是两次比较时舍去的量。

## 一次矩

给定每组，以 $\sum_iY_i$ 的中心化版本与 $\delta_q h$ 配对，按总平均用 Cauchy。于是
$$
       \mathbb E_* \|k\|_1\le
                \sqrt{A\chi_L\ \mathbb E_*|\delta_q h|^2},\qquad
       \mathbb E_* \|v-k\|_1\le M^{-1}\mathbb E_*|v|^2\lesssim A/M.
$$
将 $\mathbb E_* |v|^2=\mathbb E_*[JY\cdot v]$ 中的 $JY$ 坐标截于 $C'\sqrt{\log(2L)}$，高斯尾费用由原报告律控制，便得 (1)。坏组的角速度代价由[光滑分组](smooth.md#结论)为指数小。

整色割上还可将 $C$ 按[隐藏符号](green.md#一个实向量场的比较)分解。条件 Ising 的那一部分逐元非负，故在 $D_1$ 中贡献非正。其余只按给定 $Y,\sigma$ 后隐藏振幅造成的条件协方差收费。这里没有控制 $D_0$，特别没有把坐标的二次矩上界误作其高尾二次矩有幂下降。
