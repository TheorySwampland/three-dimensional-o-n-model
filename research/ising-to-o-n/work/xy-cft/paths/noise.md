# 从磁预测减去噪声后的一阶导数

**研究推导，待复核。** 三维零场自由 XY 在 $\beta_\chi$ 假设 W，二点单位为 $G(x)=|x|^{-q}$，$q=2\Delta$。用[两腿消去](moment.md)的有界区域和逐点矩阵 $b$，读 $Y=b\Phi+W$。设
$$
            m=E[\Phi\mid Y],\qquad n=E[W\mid Y]=Y-bm,\qquad
               U=2+\|b\|_\infty.
$$
取 $\chi$ 光滑紧支，在原点附近为一。写
$$
                 r(x)=m(x)-\int\chi(x-z)G(x-z)b(z)^\mathsf T n(dz).
$$
这使用同一份报告上的真实噪声预测，核在每个位置平方可积。以下沿用[扣除局部噪声](../gradient/regular.md)的运动法。通过多腿的先验平移和真白报告的局部更新，去掉标准柱曲率假设，常数允许随强度和观测范围增加。

## 结论

取 $\delta=D_2-q>0$，只用 W，[短距因子](../entropy/spoke.md#两个自由位置的积分)和[严格二荷指数](../endpoint/coincidence.md)允许在[两个平移输入](moment.md#两个平移上的输入)取此值。对固定 $p\ge2$ 和 $1<s<3/2+\delta$，
$$
          \boxed{\qquad
               \|r\|_{C^{1,s-1}(\text{位置};L^p)}
                                   \le C_{s,p}U^{C_{s,p}}.
           \qquad}                                                  \tag{1}
$$
位置可取任一固定紧集。还可将两侧改为先取该集上的样本 Hölder 范数再取 $p$ 阶矩。若原观测域及测试位置的总直径为 $L\ge1$，把整个几何按比例缩入单位盒，报告振幅只乘 $L^{3/2-\Delta}$，缩放窗和位置导数也都只付固定幂，因此 (1) 在这种情形仍只须 $L$ 的多项式费用。具体可在缩放后用固定的 $\chi$，最后补回截断差，此差的各阶核均避开原点，内半径只须取到原半径的 $1/L$。

## 一个有消矩的平滑层

取 $\gamma>0$ 很小，除[两腿估计](moment.md#结论)中的两个严格不等式外，还取到
$$
          (1-\gamma)(3/2+\delta)>s,\qquad
              (1-\gamma)\beta-\Delta>(1-\gamma)\delta,
                        \qquad\beta=3/2-\Delta .
$$
这是因为 $q+\delta<3/2$。取充分大的固定 $K$，$\gamma K>5$。选一枚光滑紧支概率密度 $\varphi$，用普通卷积记号置
$$
            \rho_h=\delta_0-(\delta_0-\varphi_h)^{*K},\qquad
            \psi_h=\rho_h-\rho_{2h}.
$$
$\rho_h$ 为光滑近似单位。下文 $\psi_h$ 也允许换成 $h\nabla\psi_h$ 的任一分量。令 $H=\Phi(\psi_h(x-\cdot))$，$a=h^{1-\gamma}$，$G_h(z)=E[H^1\Phi^1(z)]$。

先给 $B_a(x)$ 外报告，再在球内读至精度时刻 $t$，$0\le t\le1$。记 $m_t$ 为当前条件期望，$I_t$ 为球内创新。按[空球消矩 (4)](local.md#空球中的共同高阶差)，
$$
                 \|m_0(H)\|_p\le
                C_p (U+|\log h|)^C h^{-\Delta} (h/a)^{K-1}.       \tag{2}
$$
确实，$\psi_h$ 是 $\varphi_h-\varphi_{2h}$ 与 $K$ 份卷积乘积之和的卷积，每份乘积为 $K-1$ 枚 $\delta_0-\varphi_h$ 或 $\delta_0-\varphi_{2h}$，故消去低于 $K-1$ 阶的矩。梯度可只落在首因子。根窗的实轴上界用先验足够。由[小球追加 (2)](local.md#在半径-s-内增加真实报告)，各个 $t$ 均有
$$
       \|m_t(H)-m_0(H)\|_p\le C_p U^C h^{-\Delta}a^\beta .
$$
因此 $\|m_t(H)\|_p\le C_p U^C a^\delta$。

## 创新中消去共同核

令 $C_t(H,z)$ 为 $H$ 与 $\Phi(z)$ 的当前条件协方差矩阵。由[两腿消去 (2)](moment.md#结论)、上段的一腿估计和普通[逐点预测](../concentration/pointwise.md)，
$$
    \big\|\ \|C_t(H,\cdot)-G_h I_2\|_{L^2(B_a(x))}\big\|_p
                        \le C_p (U+|\log h|)^C a^{3/2+\delta}.      \tag{3}
$$
在球内有两条等式
$$
 \begin{aligned}
      m_1(H)-m_0(H)&=\int_0^1\!\int_{B_a(x)}
                         C_t(H,z)b(z)^\mathsf T dI_t(z),\\
      n|_{B_a(x)}
        &=I_1+b\left(\int_0^1 m_t\,dt-m_1\right)\bigg|_{B_a(x)}.
 \end{aligned}
$$

第一式由[真实更新](local.md#在半径-s-内增加真实报告)，第二式按终值 $Y=I_1+b\int_0^1m_tdt$ 和 $n=Y-bm_1$ 取得，均可先在有限正交测试上使用。当 $h$ 小时，$\chi$ 在球内所需距离全等于一。故从 $m_1(H)$ 减去相应噪声项后，球内剩余的鞅部分正好用 (3)，按鞅平方函数界支付。球内其余部分用逐点预测和 $\int_{B_a(x)}|G_h(z)|dz\le C a^{3-q}$。球外用 $n$ 是白噪声的条件投影，确定核的范数由 $\psi_h$ 的消矩给出
$$
        \|\psi_h*(\chi G)\|_{L^2(\{|z|\ge a\})}
                        \le C (h/a)^{K-1} a^{3/2-q}.
$$
这里用远离核奇点的 Taylor 余项。合并 (2)、(3)，对某个 $s'>s$ 一致得到
$$
                    \sup_x\|(\psi_h*r)(x)\|_p
                              \le C_p U^C h^{s'} .
$$
其中 $3-q>3/2+\delta$，故球内其余项也有严格余量。相同估计对 $h\nabla\psi_h$ 仍成立，亦可把任意固定次数的 $h$ 倍梯度都放在首因子。首尺度由普通磁窗矩及噪声投影支付。按二进 $h$ 对梯度求和，为估计相距 $d$ 的梯度差，在 $h<d$ 求一阶上界之和，在 $h\ge d$ 用二阶上界乘 $d$，即得 (1)。取稍高的空间指数和充分高的矩阶，按连续性定理得到所称样本范数。整个证明只使用真实报告及同一模型下的当前后验。
