# 一次降精度和后验的标量协方差

**条件定理，待复核。** [整表热流](early.md)可以只在一个精度上作比较。精度下降后粗检验精确可读，不必再沿路径传递该检验。所需的雅可比矩降至六阶，也可只用一个条件标量估计，不再指定反向过程。

沿用该文的设定一、粗解码、$\lesssim_*$、$B_i$、$U_i$ 和 $C_i$，不先作该文的设定二、三。特别 $U_i$ 为弦距至多 $h=\lceil M^4\rceil$ 的根邻域，大小至多 $C h^3$。记
$$
        Y=Y_0,\quad W=\lambda Y+\sqrt{1-\lambda^2}\,Z,\qquad
        \|D\|_{\rm op}\le\lambda\le h^{-2},
$$
其中 $Z$ 为新标准高斯。$D$ 是粗信号再生矩阵。可取 $\lambda=h^{-2}$，只须 $\kappa$ 充分小。用 $q^\lambda$ 记 $W$ 的律。

## 单一条件

取 $p_0=6/5$。一个充分条件是存在可测 $B\ge0$，$\|B\|_{6,q^\lambda}\lesssim_*1$，使
$$
      \boxed{\;
        \left|\frac{\lambda}{1-\lambda^2}
                \operatorname{Cov}_q(f(Y),Y\mid W)\right|
          \le B(W)
               \big(E_q[|\nabla f(Y)|^{p_0}\mid W]\big)^{1/p_0}.
             \;}                                                     \tag{1}
$$
可对全部有界光滑实 $f$ 提出，事实上只须对 $f=A=\ell^2$ 检验。式中左端取向量的欧氏范数。

因为高斯通道的似然可直接求导，左侧正好是
$|\nabla_W E_q[f(Y)\mid W]|$。若有[反向拉回公式 (2)](tensor.md#有限阶雅可比)，在 $s=-2\log\lambda$ 取
$$
               B(W)=\big(E[\|L_s\|_{\rm HS}^{6}\mid W]\big)^{1/6}
$$
即可。于是整表后验矩阵二次型的一个充分条件为[该页 (1)](tensor.md#有限阶雅可比)，取 $k=6$ 和 $\int_0^s a(t)dt=O(\log(1/\epsilon))$。若直接使用 (1)，仅在所选一个精度需要输入。

## 高端根的指数

对 $1\le r<4/3$ 和只读 $Y_{C_i}$ 的 $G\ge0$，有某个 $c_r>0$ 使
$$
            E_q[|\partial_i A|^rG]
                          \lesssim_* d^{r+c_r}\|G\|_{2/r,q}.         \tag{2}
$$
以 $\delta=H(p,q)\lesssim_* d$，并将 $G$ 的范数归一为一。沿用[一根得分替换](early.md#在原精度上配任意远测试)，
$$
     \partial_i A=\ell(1-\ell^2)u_i+e_i,\qquad
     \|u_i\|_{2,p}\lesssim_*d^{1-\nu},\qquad
      \|e_i\|_{2,q}\lesssim_*d^6 .
$$

$\nu>0$ 可任意小，同一高阶差商即可。各量另有任意固定高矩的多项式上界。故 $|e_i|^r$ 配 $G$ 以 Hölder 和插值只付 $O_*(d^{6(2-r)-\nu})$。

对只读外部的事件 $E$，记 $\tau=q(E)$。由 $p(E)\le 2\tau+2\delta^2$ 及同文的基场低带准备，
$$
            E_p[|u_i|^2\mathbf1_E]\lesssim_*
                        d^{2-\nu}(\tau+d^2)^{1-\nu}.               \tag{3}
$$
这里可先把前述 $\nu$ 取得更小。确实，$|u_i|^2$ 以充分接近一的略高阶插值给 $d^{2-\nu/4}$，事件在同阶可保留 $p(E)^{1-\nu/4}$。两端之间有弦距比 $c h/M$，所以可令高带余项至多 $d^{10}$。低带准备参数取 $d^{\nu/(10b)}$，$b$ 为所选能量截止，辅助带取到误差至多 $d^{10}$ 即可。若 $p$ 为倾斜律，按有界密度回到基场再作估计。

因为 $q(1-\ell^2)^2\le4p$，且 $2r/(2-r)\ge2$，
$$
 \begin{split}
   E_q[|\ell(1-\ell^2)u_i|^r\mathbf1_E]
    &\le C \big(E_p[|u_i|^2\mathbf1_E]\big)^{r/2}
                           \min(\tau,2\delta^2)^{1-r/2}.
 \end{split}
$$

将右端除以 $\tau^{r/2}$，略去 $d^{-C\nu}$ 的损失。在 $\tau\ge d^2$ 时至多为 $O_*(d^2)$，在 $d^4\le\tau<d^2$ 时至多为
$O_*(d^{2r}\tau^{1-r})\le O_*(d^{4-2r})$。若 $\tau<d^4$，直接用任意固定高阶矩给 $O_*(\tau^{1-r/2-\nu})$。因 $4-2r>r$，三段都有严格余量。

在 $1<G\le d^{-10}$ 按二进幅值应用上述事件界，每组的幅值上界乘 $\tau^{r/2}$ 至多二，组数 $O(\log(1/d))$。在 $G\le1$ 对整个空间用事件界。更大的 $G$ 按得分高矩和 $\|G\|_{2/r,q}=1$ 舍去，费用至多 $O_*(d^{10(2/r-1-\nu)})$。取 $\nu$ 足够小即得 (2)，例如 $r=6/5$ 时可取 $c_r=1/4$。

## 低端保留原来的测试

对任意 $\|g\|_{2,q^\lambda}=1$，重复[近处重抽](early.md#在低端的任意检验中略去一个高端短盒)，这次
$$
         \|\lambda |Y_{U_i}|\|_p\le C_p h^{-1/2}.
$$
因为 $|U_i|\le C h^3$ 且 $\lambda\le h^{-2}$。故给定 $Y_{C_i}$ 再独立重抽 $U_i$ 的坐标，对应低端 $W'$。在两份低端均值差的模不超过二时，条件 Hölder 取 $1<a<2/r$，如 $a=1.1$，把 $|g(W)|^r$ 换成

$$
           C_a \big(E[|g(W')|^{ar}\mid Y_{C_i}]\big)^{1/a}.
$$
其 $2/r$ 阶范数至多 $C_a$。另有概率 $O(d^{20})$ 的例外集，按 $\partial_i A$ 的高矩和 $g$ 的二阶界支付。因此取 $r=6/5$，有
$$
                  E|\nabla A(Y)|^r |g(W)|^r\lesssim_* d^{1.45}.
$$
令 $F(W)=E_q[A(Y)\mid W]$。对 (1) 乘 $|g|$ 积分，以 $6$ 和 $6/5$ 作 Hölder 后得
$$
                \|\nabla F\|_{2,q^\lambda}
                    \lesssim_* d^{1.45/r}\le d^{1.20}.
$$
普通[整表标量层](early.md#设定)给 $\|F-EF\|_{1.998,q^\lambda}\lesssim_*d^{1.20}$。

最后，若 $J(Y)=E_\xi f(DY+\xi)$、$\operatorname{Cov}\xi=I-DD^*$，则
$$
      J_\lambda(W)=E_{\xi'} f(\lambda^{-1}D W+\xi'),\qquad
      \operatorname{Cov}\xi'=I-\lambda^{-2}DD^*
$$
以新独立高斯定义，协方差半正定。按联合律，
$$
            E[J_\lambda(W)\mid Y]=J(Y),\qquad
            \|J_\lambda\|_{2,q^\lambda}\lesssim_*\omega .
$$
后一式由条件 Jensen，因为给定 $Y$ 的总高斯噪声与原来完全相同。故
$$
      |\operatorname{Cov}_{q}(A,J)|
          =|\operatorname{Cov}_{q^\lambda}(F,J_\lambda)|
          \lesssim_* d^{1.20}\omega^{0.998}
          \lesssim_* d^{1.19}\omega ,
$$
其中 $|J_\lambda|\le1$ 且 $\omega\ge d\epsilon/2$。这就给出了[有限表所需的邻场余量](early.md#回到有限表)。整个推导不在 $q^\lambda$ 上求外微分原函数，也不需要低端的匹配屏蔽。
