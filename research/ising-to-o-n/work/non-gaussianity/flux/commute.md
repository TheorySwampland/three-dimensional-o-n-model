# 三轴交换子与后验协方差

**研究推导，待复核。** 取[双报告](extra.md)和[分层精度表](block.md)的 $Y=X+\xi$、$\lambda,t,L,A$，固定 $N\ge3$。给定 $\lambda$ 和有限盒外界 $\sigma$，令 $p$ 表 $Y$ 的密度，写
$$
       m=\mathbb E[X\mid Y,\sigma,\lambda],\qquad
       C=\operatorname{Cov}(X\mid Y,\sigma,\lambda).
$$
这次取整个信号强度 $u=1$。在三个内部坐标上选两个基本转动 $K,H$，使目标转动 $J=KH-HK$。这些矩阵同时作用在各点及两份报告。定义
$$
       B(M)=K M H-H M K,\qquad
           R_K=K m-C K Y,\qquad R_H=H m-C H Y .
$$
则 $B(C)$ 反对称，沿用[按行散度](speed.md#只在两端的-fisher-矩阵上计价) $\delta_p$，有
$$
 \boxed{\begin{aligned}
       JY-\delta_p[J+B(C)] &= B(C)m+ K R_H-H R_K, \\
         \mathbb E(|R_K|^2+|R_H|^2)&\lesssim L\log(2L),\\
         \mathbb E\|B(C)\|_{\rm HS}^2&\lesssim A .
 \end{aligned}}                                                      \tag{1}
$$
期望包括精度表、实际外界和两份报告。估计关于 $-1\le t\le0$ 一致。下面用允许再作分部的判据，并说明直接估计 $B(C)m$ 的平方不可行。

## 向量误差

由高斯混合直接有
$$
       m=Y+\nabla\log p,\qquad C=I+\nabla^2\log p.
$$
所以 $C$ 的一阶导数完全对称，$B(C)$ 的普通散度等于零。第二步只用
$$
       B(C)Y=Jm-K R_H+H R_K .
$$
因而 (1) 首式成立。最后一行由[双报告 (1)](extra.md#结论)。

令 $T$ 表未加噪声的两层真实自旋，取其在外界 $\sigma$ 下的条件密度对同时角转动 $K$ 的负对数导数 $S_K(T)$。有
$$
      \mathbb E[S_K(T)^2]\lesssim L\log(2L).
$$
确实用[单侧几何延拓](speed.md#单侧几何延拓)从该两层分别向上下给转速，真实流给定 $T,\sigma$ 的条件均值即为得分，代价相同。固定各信号系数时，共同角转动保持报告的噪声核，故
$$
     \mathbb E[S_K(T)\mid Y,\sigma,\lambda]
          =-(KY)\cdot m,\qquad
     \operatorname{Cov}(X,S_K(T)\mid Y,\sigma,\lambda)
          =\nabla_Y (-(KY)\cdot m)=R_K .
$$

用精度表中各点共同的 $U_*$。给定其余精度时，$U_*$ 从零变为一等价于对[两层的缩放向量](extra.md#逐位积分) $Z$ 追加 $1/3$ 的精度。沿追加精度取 $S_K(T)$ 的条件均值鞅，其增长的方差为 $\operatorname{Cov}(Z,S_K(T)\mid\text{报告})$ 的平方积分，至多原方差。$X$ 与 $Z$ 之间的线性变换范数一致有界，且 $U_*$ 均匀。故得 $R_K$ 的平方界，另一轴亦然。此处给的是向量 $R_K$ 的普通平方，没有对它再乘算子 $C$。

## 线性部分有严格体积下界

固定表和时刻，写 $\overline{\mathbb E}$ 表平均实际外界和报告。置
$$
         Q=\overline{\mathbb E}\,m m^{\mathsf T},\qquad
                 V=B(C)m+K R_H-H R_K .
$$
有精确矩阵式
$$
       \overline{\mathbb E}\,VY^{\mathsf T}=JQ,
                  \qquad (JQ)^{\mathsf T}=-JQ .
$$
事实上 $X$ 与 $m$ 的无条件二次矩阵在色指标上均为标量，因表不区分颜色，自旋律整体正交不变。故 $B(\overline{\mathbb E}\, C)=J\overline{\mathbb E}\, C$。对 (1) 首式用线性测试分部，利用
$\overline{\mathbb E}\,YY^{\mathsf T}=I+\overline{\mathbb E}\, C+Q$
即得。

于是 $\overline{\mathbb E}\,V\cdot JY=\overline{\mathbb E}|Jm|^2\gtrsim A$。最后一步用
$$
      \overline{\mathbb E}\,Jm\cdot JY=\overline{\mathbb E}|JX|^2
                        \gtrsim A,\qquad
      \overline{\mathbb E}|JY|^2\lesssim A
$$
和 Cauchy，信号的下界来自逐点的两向量 Gram 矩阵有统一正下界。合并 (1) 的向量误差，对所有充分大的 $L$ 得
$$
                    \mathbb E|B(C)m|^2\gtrsim A.                    \tag{2}
$$

可以精确消去这些线性测试。在 $J+B(C)$ 上另加常矩阵 $JQ$，对应的余项换成
$$
                         V_0=V-JQ(Y-m).
$$
给定表后 $\overline{\mathbb E}\,V_0Y^{\mathsf T}=0$，因为 $Y-m=-\nabla\log p$。这里只去掉了线性相关，未声称 $V_0$ 的普通平方较小。

## 允许小旋度的充分条件

用[小旋度限制 (1)](curl.md#条件)，固定 $b>2$。若下式对某个 $\epsilon>0$ 成立，就有体增压 $g(\mu)\lesssim\mu^{2+\epsilon'}$，$\epsilon'>0$，
$$
     \frac1A\int_{-1}^0\mathbb E_{\sigma,\lambda}
         \sup_G\big|\mathbb E_p[G\cdot B(C)m]\big|^2dt
                              \lesssim L^{-\epsilon}.
$$
因为 $J+B(C)$ 的 Hilbert–Schmidt 范数逐表至多 $C A$，用它分部只付 $C A L^{-b}$ 的配对代价，余下两个向量误差由 (1) 控制，便可用[分组及增压](curl.md#两次替换)。同理可把 $B(C)m$ 换成 $V_0$；两种检验有幂节省是等价的。这里仅须整份观测的条件协方差，没有对中间精度的积分。不过 (2) 显示不能放开对测试的旋度限制再用 Cauchy。
