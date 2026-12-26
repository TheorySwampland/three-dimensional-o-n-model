# 只用散度时异号坐标的精确抵消

**研究推导，待复核。** 用[分量绝对值](green.md)的有限盒及记号。先在任一光滑正密度 $q$ 上取 $v=\operatorname{Proj}_{\nabla,q}JY$，$s=\delta_q JY$。假定二次矩有限，$\nabla^2\log q$ 有界。令 $c$ 按分量取绝对值，$c_i=|v_i|$，$\sigma_i=\operatorname{sgn}(v_i)$，在零处取零。此页 $\sigma_i$ 是符号，盒外资料仍写作 $\sigma$。

## 恒等式

有
$$
 \boxed{\begin{aligned}
     \mathbb E_q|\delta_q c|^2
         &=\mathbb E_q s^2+D(q),\\
     D(q)&=\mathbb E_q\sum_{i,j}(1-\sigma_i\sigma_j)
              \left[(\partial_i\partial_j\log q)\,v_i v_j
                               -(\partial_i v_j)^2\right].
 \end{aligned}}                                                      \tag{1}
$$
特别在 $q=p$ 上，$D(q)$ 平均以后不超过[有号差](green.md#只付未抵消的部分)。即使 $\partial_i\partial_j\log p$ 为负，异号两处的混合导数平方仍可减去。若在给定资料下任取一组确定非负权 $\lambda_i$，还可在 $c_i$ 上乘 $\lambda_i$，在下面的分部中保留 $\lambda_i\lambda_j$。

确实在实向量场 $w$ 上两次分部给
$$
      \mathbb E_q|\delta_q w|^2
         =\mathbb E_q\sum_{i,j}\left[
             (\partial_i w_j)(\partial_j w_i)
                       -w_i w_j\partial_i\partial_j\log q\right].
$$
先用 $w=v$：按[投影的截断](green.md#取旋转投影)，由 $\nabla^2\log q$ 有界及该文 (2)，有 $\nabla v\in L^2(q)$，且 $\partial_i v_j=\partial_j v_i$。再用 $w=c$，其弱导数为 $\partial_i c_j=\sigma_j\partial_i v_j$。两次均可先在紧支上磨光，再去截断，因为由该分部式 $\delta_q$ 在 $W^{1,2}(q)$ 到 $L^2(q)$ 间有界。两式相减得 (1)，其中同一坐标的项几乎处处为零。

## 接回幂尺度

给定原来的 $\sigma$ 和报告强度 $t$ 后，取可测分解
$$
          p=\int q_z\,d\lambda(z),\qquad C_P(q_z)\le L^B ,
$$
$B>0$ 固定。假定每份 $q_z$ 满足上节的光滑性和有界性条件，常数无需一致。各速度投影、符号和散度用该组自己的律。记
$$
        R_L=\mathbb E_\sigma\int\left[
               \mathbb E_{q_z}|\delta_{q_z}JY|^2+D(q_z)
                                      \right]d\lambda(z).
$$
由 (1)，这是非负量。则
$$
        \boxed{\qquad
          A^{-1}\mathbb E_\sigma\int T(q_z)\,d\lambda(z)
                 \lesssim
               \sqrt{\frac{\chi_L R_L\log(2L)}A}+L^{-10}.
                 \qquad}                                           \tag{2}
$$
事实上每份 $q_z$ 对 $\sum_i Y_i$ 的中心化版本与 $\delta_{q_z}c$ 配对，得到 $\mathbb E_{q_z}\sum_i|v_i|$。恢复所有平均用 Cauchy，两因子的平方至多 $A\chi_L$ 与 $R_L$。
最后对报告的每个坐标作[同一截断](green.md#取旋转投影)即可，因为重新混合全部组以后仍是原来的高斯混合。

特别当 $\chi_L\lesssim L^{1-\eta}$，例如 $N=3,4$ 的[偶周期端点](../summable/strict.md#结论)，若能在 $-1\le t\le0$ 上一致取 $R_L\lesssim L^{1+\eta/2}$，则[条件均值分组](../nullcone/group.md#结论)给体化学势增压的严格幂改进。若某些组只作为坏组，其余量用 $\mathbb E|JY|^2$ 计价，按该文同样处理，(2) 左边仅计好组而 $R_L$ 也只计好组。

[光滑组](smooth.md)可以让所有额外角度信息至多一个给定的负幂误差加原先的 $C L\log(2L)$，且坏组代价指数小。于是剩余条件只在 (1) 的有号差上。这里尚无对该差的足够上界。
