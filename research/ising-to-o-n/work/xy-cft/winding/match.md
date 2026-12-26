# 匹配两侧的接合响应与自由半图预测

**研究推导，待复核。** 取任意有限自由零场铁磁 XY 图的两个相同副本，记一份图的复二点为 $B$。在给定点表上将每点与其副本接边，边强 $t\lambda_i$，$t\ge0,\lambda_i\ge0$，记 $\Lambda=\operatorname{diag}(\lambda)$。取非负实窗 $w$ 在第一份上，$w^*$ 在第二份的镜像位置，用 $G_t$ 表当前核。写
$$
         m=B w,\qquad A=m^{\mathsf T}\Lambda m,\qquad
         \rho=\|\Lambda^{1/2}B\Lambda^{1/2}\|,\qquad
         F_t=G_t(w,w^*).
$$
当 $t\rho<2$ 时有
$$
  \boxed{\qquad
       \frac{tA}{2}(1-t^2\rho^2/4)\le F_t
                        \le\frac{tA}{2(1-t^2\rho^2/4)}.
        \qquad}                                                     \tag{1}
$$
不要求支撑表很小或稀疏，也没有配分比。相比[一般接合](glue.md)，下界对两点间原有信号 $A$ 为一次。

## 反射项的微分

记 $P_t(i,j)=G_t(i,j^*)$。它半正定，因匹配边的 Fourier 系数非负，按这些边展开，两份内部图的条件配分互为反射共轭。再记第一份内部核为 $B_t$。令 $K=\Lambda^{1/2} B\Lambda^{1/2}$。由[两侧逐项迭代](glue.md#接合两张图)，有逐项上界
$$
      \Lambda^{1/2}P_t\Lambda^{1/2}
          \le \tfrac t2 K^2(I-t^2 K^2/4)^{-1},\qquad
      F_t\le\tfrac t2 m^{\mathsf T}\Lambda^{1/2}
                  (I-t^2K^2/4)^{-1}\Lambda^{1/2}m.
$$
这给 (1) 上界。对于逐项非负的对称阵可用非负向量计算范数，故
$$
   (P_t w)^{\mathsf T}\Lambda(P_t w)
       \le \|\Lambda^{1/2}P_t\Lambda^{1/2}\| F_t
       \le \frac{t\rho^2}{2(1-t^2\rho^2/4)}F_t .
$$
第一步用 $P_t\succeq0$。由[割边导数 (4)](glue.md#接合两张图)及 $(B_t w)^{\mathsf T}\Lambda(B_t w)\ge A$，
$$
       F'_t\ge\frac A2-\frac{3t\rho^2}{4(1-t^2\rho^2/4)}F_t .
$$
乘积分因子 $(1-t^2\rho^2/4)^{-3/2}$ 后用
$\int_0^t (1-s^2\rho^2/4)^{-3/2}ds=t/\sqrt{1-t^2\rho^2/4}$，得 (1)。

## 选取每点接合强度

令 $S$ 为 $\lambda_i>0$ 的位置，$c=2/\sqrt3$。在原强度表上有
$$
 \boxed{\qquad
 F_1\ \ge\ \frac2{3\sqrt3}
       \sup_{p\ge0,\ \operatorname{supp}p\subset S}
       \left(2m^{\mathsf T}p-p^{\mathsf T}Bp
                                  - c\sum_{i\in S}p_i^2/\lambda_i\right).
 \qquad}                                                            \tag{2}
$$
可取某些或全部 $\lambda_i=\infty$，即直接识别对应位置，两图内部边能量相加。各项数据仍用识别前的自由图。特别，如果一整张分隔面在两份图中分别只带一半面内耦合，识别所得正是原来的分隔面。

取右侧的最大点 $p$，正定性保证存在。对 $i$ 在正支撑上，
$$
                 (Bp)_i+c\,p_i/\lambda_i=m_i>0 .
$$
故上确界为 $m^{\mathsf T}p$。取 $D_i=p_i/m_i$ 于此支撑，其余取零。$D^{1/2} B D^{1/2}$ 在支撑上将严格正向量 $D^{1/2}m$ 映到不超过自身的向量，故其范数至多一。又 $cD\le\Lambda$。以 $D$ 代 $\Lambda$，在 $t=c$ 用 (1)，再由 Ginibre 恢复原边强，就得到 (2)。指定强度无穷时用 $e^{L\cos\theta}/I_0(L)$ 趋于圆周上的单位点质量即可。

由 (1) 还可在 $\rho\le1$ 时直接得到 $F_1\asymp A$。这些结论未对强接合情形给出 $F_1$ 被右端预测量控制的反向不等式。真实接合后将 $w$ 投影到公共点自旋的线性空间还涉及接合后的二点核。
