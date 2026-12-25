# 高斯符号报告中的线性熵代价和后验均值

**研究推导，待复核。** [沿桥的成批检验](scan.md)可用每个位置的一份弱高斯报告代替抽签真符号。这样能直接把二荷响应转成对后验均值的积分。这里仍是三维最近邻、固定有限整数 $N\ge3$、偶周期磁化率端点 $\beta_*$、W 及纯牛顿可积纪录，取极限的次序与所引页相同。

## 条件于一根轴的绝对值

沿用[原图检验](entropycharge.md#原图上的检验)的 $X,Z,f,B$。在每点以 $X_i$ 表原图第一轴，单位球面坐标不含 $\sqrt2$，$r_i=|X_i|$，$\sigma_i$ 是符号。取 $n=R^3,\ a_R=\sqrt{2/(n g_R)}$。给定整表 $r$，在 $B_R$ 报告
$$
           Y_i(s)=\sqrt s\,a_R r_i\sigma_i+W_i ,
                            \qquad W_i\text{ 独立标准正态}.
$$
定义
$$
 \begin{aligned}
      P_{r,s}&=\operatorname{Law}(Y(s)\mid r),\qquad
           F_s(r)=D(P_{r,s}\Vert\gamma_0),\\
      m_i(s)&=\mathbb E[X_i\mid r,Y(s)],\qquad
      \gamma_0=\text{同维标准正态律}.
 \end{aligned}
$$
则存在 $c>0,t_0<\infty$，使每个固定 $t\ge t_0$ 都有
$$
 \boxed{\qquad
 \begin{aligned}
  \liminf_R \frac1t\,\mathbb E[
           (X_R(f)^2-Z_R(f)^2) F_t(r)] &\ge c,\\
  \liminf_R\frac1{tn g_R}\int_0^t
    \mathbb E\left[
        (V_X-V_Z)\sum_{i\in B_R}m_i(s)^2\right]ds&\ge c,
 \end{aligned}
 \qquad}                                                           \tag{1}
$$
其中 $V_X=\mathbb E[X_R(f)^2\mid r],\ V_Z=\mathbb E[Z_R(f)^2\mid r]$。不能把第二行的差直接换成两枚真实磁平方之差，因为报告本身读到了 $X$ 符号。两行在每份有限图上左边取极限以前已相同，确实由[高斯创新公式](../../ising-iii/plateau/information.md#熵与条件协方差)，
$$
             F_t(r)=\frac1{n g_R}\int_0^t
                        \sum_{i\in B_R}\mathbb E[m_i(s)^2\mid r]\,ds .
                                                                    \tag{2}
$$

## 符号图的超模序

给两份振幅 $0\le r'\le r$，在全图分别取符号边强 $\beta_*r'_ir'_j$ 及 $\beta_*r_ir_j$。以 $\widetilde P_{r',r,t}$ 表符号用较小边强、但报告仍用 $\sqrt t\,a_R r_i\sigma_i$ 的律。对每一对振幅，
$$
   \boxed{\qquad
    D(P_{r,t}\Vert\widetilde P_{r',r,t})\le
           F_t(r)-D(\widetilde P_{r',r,t}\Vert\gamma_0)
                     \le F_t(r)-F_t(r') .
       \qquad}                                                       \tag{3}
$$
确实 $\psi=\log(d\widetilde P_{r',r,t}/d\gamma_0)$ 的任意不同两坐标的混合偏导是
$$
         t a_R^2 r_i r_j
            \operatorname{Cov}_{r',h}(\sigma_i,\sigma_j)\ge0,
                              \qquad h_i=\sqrt t\,a_R r_i y_i ,
$$
盒外 $h=0$。故对每份固定噪声，$\psi(\sqrt t\,a_R r\sigma+W)$ 对符号超模。[合并 FK 块的比较 (2)](signentropy.md#两个耦合表)给
$\int\psi\,dP_{r,t}\ge\int\psi\,d\widetilde P_{r',r,t}$，即首式。对第二式，在每个坐标独立用 $r_i'/r_i$ 乘报告再添适量标准高斯噪声，保证纯噪声律不变。所得信号正是较小幅度。零分母时该点直接取纯噪声。相对熵的数据处理给出末式。因此 $F_t$ 本身也沿每个振幅不减。

## 代入真实桥

取[两份资料](signentropy.md#比较两份符号资料)的真实 $f,f$ 桥，除该轴外的全部真实坐标记为 $Y^\perp$，令 $r_i=\sqrt{1-|Y_i^\perp|^2}$，$r_i'=\sqrt{r_i^2-T_i}$。维持共同的 $(\gamma,Y^\perp)$ 边缘，在 $\mathbb P_t$ 与 $\mathbb P_t'$ 下分别附加 $P_{r,t}$ 和 $\widetilde P_{r',r,t}$ 报告。则
$$
          \liminf_R\min\{D(\mathbb P_t\Vert\mathbb P_t'),
                         D(\mathbb P_t'\Vert\mathbb P_t)\}
                                               \ge c t .            \tag{4}
$$
只需验证[检验所用的两份极限 (2)](scan.md#两份资料可共同读到的极限)。对固定磁窗 $h$ 取报告的
$$
                   (tn)^{-1/2}\sum_{i\in B_R} h(i/R)Y_i(t).
$$
第一项是真空或余图磁窗，另有方差强度 $1/t$ 的独立白噪声。$\mathbb P_t'$ 下把 $r$ 换成 $r'$ 仅在被访问点可能有差，每个点的费用至多 $C_h/(n\sqrt{g_R})$，故按[访问次数的估计](signentropy.md#稀疏符号的白噪声)总误差在一次平均下趋零。因而所引页两行极限都成立，$\tau$ 改成 $1/t$，局部截断、有限程性和连通盒计数全部照用。这里在 $\mathbb P_t'$ 下使用较大报告幅度是为了 (3) 的比较，并未说在整张格点报告上改回真实幅度的总变差趋零。

在 (3) 中对共同边缘积分，首项恰是 $D(\mathbb P_t\Vert\mathbb P_t')$。同一桥分别归给 $X,Z$ 两轴，末项的期望恰为
$$
          \frac{\mathbb E[(X_R(f)^2-Z_R(f)^2)F_t(|X|)]}
                       {\mathbb E X_R(f)^2}
$$
由[两种归桥](entropycharge.md#反向读一条桥)即得。因此 (4) 和分母趋一给出 (1)。

## 不能交换格距与大精度

在 $b_R/g_R\to\zeta$ 的子列上，若先固定有限图再令 $t\to\infty$，则 (1) 左侧两行都有精确值
$$
 \begin{aligned}
       \lim_R\lim_{t\to\infty}\frac1t\mathbb E[
                (X_R(f)^2-Z_R(f)^2)F_t(r)]
         &=\lim_R\frac1{n g_R}
                  \mathbb E[(X_R(f)^2-Z_R(f)^2)
                                \sum_{i\in B_R}X_i^2]\\
         &=\alpha\zeta\int_B (Gf)^2,\qquad \alpha=1/\sqrt2 .
 \end{aligned}                                                       \tag{5}
$$
首式用 (2) 以及每个被测位置的均方预测误差趋零。第二式用[纯无迹张量](../frequency/residual.md#等式)，
$\sum_{i\in B_R}(X_i^2-1/N)/(\alpha m_R)$ 在极限为本轴 Wick 平方的一半减所有轴相应量的平均。与两磁平方差配对时平均项相消。盒指标可由光滑窗内外逼近，边界带的误差用[二荷矩界](../../large-charge/tensorhardy.md#结论)及 $2\rho<3$ 消去。

特别，当 $\zeta=0$ 时完全报告的 (5) 为零，然而按 (1) 的次序有
$$
 \boxed{\quad
    \limsup_R\frac1{tn g_R}\int_0^t
      \mathbb E\left[(V_X-V_Z)\sum_{i\in B_R}
             \operatorname{Var}(X_i\mid r,Y(s))\right]ds\le -c
                           \qquad(t\ge t_0).
          \quad}                                                     \tag{6}
$$
这是用 $\operatorname{Var}(X_i\mid r,Y(s))=r_i^2-m_i(s)^2$ 直接相减。未报告和完全报告的条件方差都不能给出这份负响应。这里还不能把整段平均下界改成对每一份固定剂量的下界。
