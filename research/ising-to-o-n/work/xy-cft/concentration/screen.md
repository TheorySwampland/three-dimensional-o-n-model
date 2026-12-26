# 积分后的有号屏蔽可用一份稀疏完整真角表

**研究推导，待复核。** 三维自由 XY 在 $\beta_\chi$，假设[非零全格距极限](../normalization.md)。由[严格指数](../endpoint/strict.md)，$1<q=2\Delta<3/2$。这里不加 $q\le6/5$、真二荷指数下界、标准柱曲率或连续场 Markov 性。本页处理[有号屏蔽 (S)](../pressure/kernel.md#唯一的屏蔽前提)中**积分后的后验乘积**。与[逐报告屏蔽比较](../channel/coin.md)不同，本页不把绝对值移进报告平均内。

## 定理

格步单位，固定 $0<r<u<v<w$。取 $A$ 为 $Q_{rR}$ 内全部原角，$B$ 为 $Q_{wR}$ 外全部原角，观测区域为 $E=Q_{vR}\setminus Q_{uR}$。边界均可就近取整。设
$$
                   B_R=R^3 E[s_0^1 s_{Re_1}^1] .
$$
报告 $G$ 为 $E$ 中每点读 $\sqrt{t/B_R}\,s_i$ 加各自独立的标准二维高斯。稀疏报告 $Y$ 选择下列任一项：
* 以概率 $t/(2B_R)$ 在每点独立保留整枚真角；
* 以概率 $\pi^2t/(8 B_R)$ 在每点独立保留一枚真号，在保留后独立均匀选一个坐标并公开。

$M$ 表完整位置与选轴计划。对指定计划 $m$ 定义
$$
 \begin{aligned}
  \Lambda_{Y,m}&=\int P(A\in\cdot\mid Y=y,M=m)
                    \otimes P(B\in\cdot\mid Y=y,M=m)
                                           \,dP_{Y\mid M=m}(y),\\
  \Lambda_G&=\int P(A\in\cdot\mid G=z)
                    \otimes P(B\in\cdot\mid G=z)\,dP_G(z).
 \end{aligned}
$$
存在 $c,\xi>0$，对 $1\le t\le\log^\xi R$ 或任意固定 $0<t<1$，有
$$
       \boxed{\quad
                 E_M\|\Lambda_{Y,M}-\Lambda_G\|_{\rm TV}
                                      \le C R^{-c}.
       \quad}                                                       \tag{1}
$$
内外两端可再作任意私有处理。全变差取有号质量积分。固定 $A$ 的相对坐标编号，在允许的小范围内整体移动 $A$，对 (1) 内的密度差作任意固定阶宏观位置的一格差商，仍有正幂余量。

从而屏蔽检验中
$$
          \inf_{t>0}\limsup_R\|P_{A,B}-\Lambda_G\|_{\rm TV}=0
$$
等价于以 $E_M\|P_{A,B}-\Lambda_{Y,M}\|_{\rm TV}$ 替代该距离所得的条件，也等价于以 $\|P_{A,B}-E_M\Lambda_{Y,M}\|_{\rm TV}$ 替代。对第一种替代，实际计划的距离与高斯距离之差还在任意固定阶平均及概率中趋零。若原 (S) 取其它固定二点单位，等价地重新标记 $t$ 即可。**本页没有证明这些距离趋零。**

## 只近似内端

记 $\mu,\nu$ 为 $A,B$ 的真边缘，$V_Y,V_G$ 为[共同块和](jitter.md)的报告及小噪声。取该文的共同概率密度 $\psi(v,x)$，$\|\psi(v,\cdot)\|_{L^2(\mu)}\le R^\omega$，$\omega$ 将在最后固定。定义 $L^2(\mu)$ 值函数
$$
          H_m(b)=E[\psi(V_Y,\cdot)\mid B=b,M=m],\qquad
          H_0(b)=E[\psi(V_G,\cdot)\mid B=b] .
$$
下标 $0$ 只指高斯实验。按后验乘积的定义，将内端的条件分布换成 $\psi$ 后，外端可直接用联合真实样本计算。因此[内端的共同近似 (1)](jitter.md#两种块和)给
$$
 \begin{aligned}
        E_M\|\Lambda_{Y,M}-H_M\,\mu\otimes\nu\|_{\rm TV}
                  +\|\Lambda_G-H_0\,\mu\otimes\nu\|_{\rm TV}
                           \le C R^{-c(\omega)} .                    \tag{2}
 \end{aligned}
$$
这里 $H_m\,\mu\otimes\nu$ 指 $H_m(b)(x)d\mu(x)d\nu(b)$。这一步无须控制给定外端 $B$ 后的报告密度。

## 同一计划作两次

令
$$
                k(v,v')=\int\psi(v,x)\psi(v',x)\,d\mu(x).
$$
按 Cauchy，$|k|\le R^{2\omega}$，与输出维数及内端表长无关。给定 $B$ 后，稀疏版用同一计划对两份条件独立原场各读一次，高斯版另加独立噪声。则
$$
 \begin{aligned}
       E_{B,M}\|H_M(B)-H_0(B)\|_{L^2(\mu)}^2
          &= E k(V_Y,V_Y')-2 E k(V_Y,V_G')
                                    + E k(V_G,V_G')\\
          &\le C R^{2\omega-c_1}.
 \end{aligned}                                                       \tag{3}
$$
最后一步用[同一稀疏计划的条件中心极限 (1)](plan.md#结论)及其混合版本。先选该文的块大小、小噪声及 $c_1$，再取 $\omega<c_1/4$。对 (3) 用 Cauchy，与 (2) 合并即得 (1)。这里两样本之间来自同一计划的交叉协方差是关键，若各自抽一份计划，只能比较已对计划平均的律。

## 移动与格点的差商

设 $A_s$ 以 $R s$ 为中心，$s\in R^{-1}\mathbb Z^3$ 且位移模小于 $(u-r)/8$。用上文 $A_s$ 代 $A$，间隙仍有共同的正比例，各项常数可一致取值。因此 (1) 的未取导界一致成立。给定每份计划后，$B,Y$ 联合律均不随 $s$ 改变。故对 $\Lambda_{Y,M}(s)$ 作任意固定阶差商并在计划上取平均，其全变差至多为内端条件律相同差商的平均。由[整盒相对外报告的差商](full.md#定理)得至多 $C_k(1+t)^{C_k}$，高斯版亦然。该文半径可改为此处任意固定正比例，只须把各坐标阈值选在 $r$ 与 $u$ 之间、留共同正的余量。真号由真角降级得到。

在更小的固定中心盒上，用[格上实插值](newton.md#格上插值)，对计划加权的有号测度取模一对偶测试，阶数 $m=2k+2$，区间宽度 $R^{-c/m}$。由 (1) 和第 $m$ 阶的 $R^{o(1)}$ 上界，得
$$
               E_M\|\nabla_s^\alpha
                      (\Lambda_{Y,M}(s)-\Lambda_G(s))\|_{\rm TV}
                                      \le C_k R^{-c/3}.
$$
未用到真实 $P_{A_s,B}$ 本身对相对位移的一致差商界。
