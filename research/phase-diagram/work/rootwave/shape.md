# 整盒磁化模长的极限律与逐温度矩

研究推导，待复核。三维最近邻单位球面，$N\ge2$，$\beta$ 在有序集内任意紧区间 $J$，$L$ 沿二次幂增长，$V=L^3$，期望取严格周期零场。写 $m=m_*(\beta),\rho=\rho(\beta)$，$D=\partial_\beta$，$d=(N-1)/2$。取
$$
      B=\left|\frac1V\sum_x s_x\right|^2,\qquad
      X_L=L(\sqrt B/m-1),\qquad
      \lambda_n=4\pi^2|n|^2\quad(0\ne n\in\mathbb Z^3).
$$
记 $g_\square<0$ 为[周期压强常数 (1)](../thermal/casimir.md#结论)中同名常数。这里将同一尺度正场配分转换为**零场模长的分布**。

## 结论

让 $Y_n$ 为独立同分布的 Gamma 随机变量，形状参数 $d$，率为一。定义
$$
 \begin{aligned}
   X_\rho&=\frac1\rho\left[-d g_\square+
                     \sum_{n\ne0}\frac{d-Y_n}{\lambda_n}\right],\\
   A_\rho(z)&=\mathbb E e^{z X_\rho}
     =\exp\!\left[d\left(-g_\square\frac{z}{\rho}
       +\sum_{n\ne0}
        \left(\frac z{\rho\lambda_n}-
                    \log(1+z/(\rho\lambda_n))\right)\right)\right] .
 \end{aligned}                                                       \tag{1}
$$
第一行级数在 $L^2$ 收敛，来自 $\sum\lambda_n^{-2}<\infty$。第二行在 $\operatorname{Re}z>-\rho\lambda_{e_1}$ 有效，对局部取高于一次的绝对矩可由有限乘积直接验证。求和遍历有正负的全部格频。

有 $X_L\Rightarrow X_\rho$。而且有 $\eta>0$，对任意固定整数 $k,l\ge0$，
$$
       \boxed{\qquad D^k\mu_0 X_L^l
                    =D^k\mathbb E X_\rho^l+O_{k,l}(L^{-\eta}).\qquad} \tag{2}
$$
在 $J$ 上一致，$D$ 包括被测函数中的 $m(\beta)$。特别地，
$$
     \mu_0 X_L=-d g_\square/\rho+O(L^{-\eta}),\qquad
     \operatorname{Var}_0 X_L=
               d\rho^{-2}\sum_{n\ne0}\lambda_n^{-2}+O(L^{-\eta})
$$
且可逐项固定阶变温。对有界实区间内的 $t$，$\mu_0 X_L^l e^{\mathrm i t X_L}$ 一致趋于 $\mathbb E X_\rho^l e^{\mathrm i t X_\rho}$，此处不对傅里叶变换的余项作变温。

## 先在实场读出配分

令 $Z_L(h),p(h)$ 分别为周期配分与体压强。给定 $T>1$，取 $\delta>0$ 充分小，$L^{-\delta}\le t\le T$，$h=t/(mL^2)$。用[纵向系数 (1)](../thermal/temperature.md#结论)积分，再用[周期压强 (1)、(5)](../thermal/casimir.md#与体量作差后积分)，有某个 $\eta_0>0$ 使
$$
 \begin{aligned}
  V[p(h)-p(0)]&=Lt+\frac d{6\pi}(t/\rho)^{3/2}
                                          +O(L^{-\eta_0}),\\
  \log Z_L(h)-Vp(h)&=d\int_{t/\rho}^\infty G(v)\,dv+O(L^{-\eta_0}),\\
  \log Z_L(0)-Vp(0)&=d\log(\rho L)+dC_\square-\log c_N+O(L^{-\eta_0}).
 \end{aligned}                                                       \tag{3}
$$
$G,C_\square,c_N$ 同该文，使用其允许的场窗时将 $\delta$ 预先取得更小。写 $\Phi$ 为单球面的配分。按零场全局旋转，
$$
             Z_L(h)/Z_L(0)=\mu_0 \Phi(t L\sqrt B/m) .
$$
由 $\Phi(v)=c_N e^v v^{-d}(1+O(1/v))$ 和 (3)，得到
$$
 \begin{aligned}
  c_N^{-1}(t L)^d e^{-Lt}\mu_0 \Phi(t L\sqrt B/m)
       &=\exp(d\,f(t/\rho)+O(L^{-\eta_0})),\\
  f(u)&=\frac{u^{3/2}}{6\pi}+
                  \int_u^\infty G(v)\,dv-C_\square+\log u .
 \end{aligned}                                                       \tag{4}
$$
由[立方核 (2)](../thermal/casimir.md#立方体的核)，$f(0+)=0,\ f'(0+)=-g_\square$，且
$$
              f''(u)=\sum_{n\ne0}(\lambda_n+u)^{-2}.
$$
故 $\exp(d\,f(t/\rho))=A_\rho(t)$，且 (4) 的右侧一致有界。

说明 (4) 左侧可用 $\mu_0 e^{tX_L}$ 代替。在 $\sqrt B/m<1/2$ 上两者的贡献均按 $L^{1-\delta}$ 指数小。其余部分左侧被积函数为
$$
       e^{tX_L}(\sqrt B/m)^{-d}(1+O(L^{-1+\delta})).
$$
这里 $\sqrt B/m$ 上下有正界。于是 (4) 用到 $T+1$，可先得 $\sup_{0\le t\le T+1}\mu_0 e^{t X_L}\le C$，只需取右端点再用凸性。由[整盒矩 (1)](../thermal/round.md#结论)和[磁化平方展开 (1)](../thermal/casimir.md#结论)，$\mu_0|X_L|^b\le C_b$ 对任意固定 $b$ 成立。因而
$$
      \sup_{0\le t\le T}\mu_0 |X_L|^b e^{tX_L}\le C_{b,T}
$$
也成立，正半轴用 $T+1$。将 $(\sqrt B/m)^{-d}$ 换成一只多付 $C/L$。于是缩小 $\eta_0$ 后，
$$
        \sup_{L^{-\delta}\le t\le T}
             |\mu_0 e^{t X_L}-A_\rho(t)|\le C L^{-\eta_0}.            \tag{5}
$$

## 矩及其变温

在 $[0,T]$，(5) 中的差的任意固定阶实导数一致有界。给定 $l$，以步长 $L^{-\tau}$ 用前 $b$ 个正整数倍处的值外推原点 $l$ 阶导数。取 $0<\tau<\delta$ 且 $l\tau<\eta_0/4$，再取 $b$ 使 $(b-l)\tau>\eta_0$。多项式插值给误差
$$
       O_{b,l}(L^{l\tau-\eta_0}+L^{-(b-l)\tau}).
$$
这证明 (2) 的 $k=0$。矩确定性由 (1) 在原点有邻域指数矩。沿任意收敛的温度列使用矩界和矩确定性，即得分布收敛及所述带矩傅里叶变换的一致收敛。

下面对实际温度求导，只需证明任意固定 $k,l$ 和任意 $\epsilon>0$ 时
$$
                  |D^k \mu_0 X_L^l|\le C_{k,l,\epsilon}L^\epsilon . \tag{6}
$$
确实 $m,\rho$ 在 $J$ 上光滑，见[任意阶变温 (1)](../thermal/smoothness.md#结论)。在稍大有序紧区间用前段的 $k=0$ 和 (6)，在 $\beta$ 变量作同样的高阶实插值，取 $\epsilon$ 充分小，即得 (2)，$\eta$ 可取 $\eta_0/4$。

为证 (6)，沿用[小场模长矩 (4)](../thermal/flat.md#整盒模长的各个标记数)与其[降回零场的 Taylor 展开](../thermal/flat.md#从小场降回零场)。写 $h_-=L^{-2-\theta}$，$a=\mu_{h_-}B$，$\widetilde X=L(B-a)$。先证
$$
                    |D^k\mu_0\widetilde X^b|\le C_{k,b,\epsilon} L^\epsilon
                        \qquad (b\ge0\ \text{固定}).
$$
确实在该展开中把 $Z$ 换为 $\widetilde X^b$，直接用
$$
    \mu_0\widetilde X^b
    =\mu_{h_-}[\widetilde X^b g(B,a)]/\mu_{h_-}g(B,a).
$$
截断多项式只用 (4) 首行的同一估计，分母有一致正下界。余项及其温度导数按该文同样任意压小，多乘 $\widetilde X^b$ 或其显式导数至多补一个固定幂，(4) 所需的 $\theta$ 上限与截断次数无关。特别地 $\widetilde X-\mu_0\widetilde X=L(B-\mu_0 B)$ 的各阶矩也满足 (6) 的界。由[磁化平方的变温 (3)](../thermal/excess.md#任意固定阶的周期差)，$L(\mu_0 B-m^2)$ 的所有固定阶温度导数一致有界。因此 $Y=L(B/m^2-1)$ 也有同样的变温矩界。

最后在 $v=0$ 展开 $(\sqrt{1+v}-1)^l$ 至高固定阶 $b$，代入 $v=Y/L$ 并乘 $L^l$。多项式自 $l$ 次起，各项满足 (6)。在 $|v|\le1/2$，余项的至多 $k$ 阶显式温度导数至多 $C L^l |v|^{b+1-k}$。在其余位置直接对 $\sqrt B/m$ 中的 $m$ 求导，费用至多 $C L^l$。两部分期望均可由 $Y$ 的固定阶绝对矩压到任意负幂，吸收测度求导最多付的 $C_k V^k$。这里只在逐构形求导后作分区估计，未对分区本身求导。故 (6) 成立。
