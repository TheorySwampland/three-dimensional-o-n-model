# 真面二次预测与二荷二点的严格缺口

**研究推导，待复核。** 取三维零场最近邻模型，固定有限 $N\ge3$，偶周期磁化率端点，先取热力学极限，采用 [W、可积二荷纪录和共同子列](../onset/reflection.md#一项可观测的差)。磁核为径向正 Yukawa 混合，二荷核不要求径向。置
$$
   j(r)=rG(re_1),\qquad
   a=\limsup_{r\downarrow0}\frac{\log j(r)}{\log(1/r)},\qquad
   L(v)=\frac{K(v)-\alpha^2G(v)^2}{2\alpha^2}.
$$
由[磁链界 (3)](../tensor/apply.md#结论)知 $G^2/2\le L\le3G^2/2$。$j$ 是正测度的 Laplace 变换，故不增且对数凸。可积纪录给 $0\le a<1/2$，因为 $2\alpha^2 G^2\le K$ 且轴向 $K(re_1)\lesssim r^{-2\rho_0}$，$\rho_0<3/2$。

## 结论

若 $a\le1/5$，则对**每个**非负非零光滑紧支窗 $\phi$，置 $\phi_r(x)=r^{-3}\phi(x/r)$，有
$$
         \boxed{\qquad
             \liminf_{r\downarrow0}
             \frac{(\phi_r,\phi_r)_K}
                  {2\alpha^2(\phi_r,\phi_r)_{G^2}}<2 .
         \qquad}                                                    \tag{1}
$$
这里 $(v,w)_H=\iint v(y)H(y-z)w(z)\,dy\,dz$。因此在这个范围，不需高阶复制就能严格排除二荷二点的全面饱和。$a$ 只衡量这条极限磁核自身的短距增长。未将其与原格点上指数直接等同。

## 二次测试

给定正侧点 $x$、严格负侧任一非负光滑紧支窗 $w$，令 $h=G(x-\theta x)$，$\theta$ 为关于坐标零平面的反射。写
$$
    T_x(w)=\iint w(y)w(z)G(x-y)G(x-z)G(y-z)\,dy\,dz .
$$
则
$$
    \boxed{\quad
        \bigg(\int w(y)L(x-y)\,dy\bigg)^2
                \le \frac{h^2}4(w,w)_L+\frac h2 T_x(w) .
          \quad}                                                   \tag{2}
$$
使用[单侧预测 (2)](../onset/reflection.md#一项可观测的差)中的
$Z=E_{11-22}-\alpha{:X_2^2:}/2$，其协方差为 $\alpha^2 L$。整个 $E_{11-22}$ 场因交换两根轴而对称，与高斯场 $X$ 独立。因此 $Z$ 的三点全来自第二项，等于 $-\alpha^3 G(x-y)G(x-z)G(y-z)$。对 $Z$ 除以 $\alpha$ 得 $\widetilde Z$。在预测界中用任意 $c\in\mathbb R$ 的非负测试 $(c+\widetilde Z(w))^2$，高矩界允许截断再放开。正侧窗取逼近 $x$ 的概率窗，连续性给
$$
        2c\int w(y)L(x-y)\,dy-T_x(w)
                  \le \frac h2(c^2+(w,w)_L).
$$
对 $c$ 优化即得 (2)。

## 半空间的反演

设 $\mu$ 是支在三维开单位球中的光滑紧支概率密度。对 $A,B$ 独立服从 $\mu$，记
$$
     r=|e_1+A|,\qquad s=|e_1+B|,\qquad d=|A-B|,\qquad
     I_\lambda(\mu)=\mathbb E d^{-\lambda}.
$$
取 $x=(t/2)e_1$，$t>0$。由 $A$ 到负半空间作映射
$$
      y=x-t\frac{e_1+A}{r^2}.
$$
同理由 $B$ 得 $z$。这是开球到开负半空间的光滑双射，$|x-y|=t/r$、$|x-z|=t/s$、$|y-z|=td/(rs)$。令 $w_t(y)\,dy$ 为 $(t/r)^2r^{-2a}d\mu(A)$ 的推前。设
$$
     J_t=\int w_t(y)G(x-y)^2\,dy=\mathbb E\,r^{-2a}j(t/r)^2,\quad
     P_t=\int w_t(y)L(x-y)\,dy .
$$
代入 (2)，右边以 $L\le3G^2/2$ 放大，得
$$
 \begin{aligned}
    P_t^2\le {}&
     \frac38\mathbb E\left[
       \frac{j(t)^2 j(td/(rs))^2}{(rs)^{2a}d^2}\right]\\
      &+\frac12\mathbb E\left[
       \frac{j(t)j(t/r)j(t/s)j(td/(rs))}{(rs)^{2a}d}\right].
 \end{aligned}                                                     \tag{3}
$$

## 按尺度平均

取 $\beta_n=a+n^{-3}$。可选 $\epsilon_n\to0$ 使
$$
 V_n(b)=\int_0^b t^{4\beta_n}j(t)^4\,\frac{dt}t,\qquad
 \frac{V_n(c\epsilon_n)}{V_n(\epsilon_n)}\longrightarrow1
                         \quad(0<c<\infty).
$$
$V_n(b)$ 有限由 $a$ 的定义。只需对充分大的 $n$ 取 $\epsilon_n<1/n$ 且 $V_n(n\epsilon_n)\le(1+1/n)V_n(\epsilon_n/n)$。否则在所有充分小的 $b$ 上有 $V_n(b/n^2)<V_n(b)/(1+1/n)$。迭代得 $V_n(b)\lesssim_n b^{\eta_n}$，$\eta_n=\log(1+1/n)/(2\log n)>4/n^3$。以 $[b/2,b]$ 上的积分及 $j$ 不增反推 $j(b)\lesssim_n b^{-\beta_n+\eta_n/4}$，与 $a$ 的定义矛盾。

在 $0<t<\epsilon_n$ 上用测度 $d\sigma_n=t^{4\beta_n}d\log t/V_n(\epsilon_n)$。于是
$$
        \int j(ct)^4\,d\sigma_n\longrightarrow c^{-4a}
                       \qquad(0<c<\infty).
$$
在 $c$ 的正紧区间一致收敛，由单调性即可。对 $0<c<1$，左边至多 $c^{-4\beta_n}$。在 (3) 右侧对每四份 $j$ 用 Hölder，$r,s$ 有正下界，$d^{-2-2\beta_n}$ 在对角附近有可积支配。由此
$$
     \limsup_n \int P_t^2\,d\sigma_n\le
                   \frac38 I_{2+2a}(\mu)+\frac12 I_{1+a}(\mu).        \tag{4}
$$
另一方面 $j(t/r)^2j(t/s)^2\ge j(t(r^{-1}+s^{-1})/2)^4$，故
$$
   \liminf_n\int J_t^2\,d\sigma_n
       \ge \mathbb E\left(\frac{2\sqrt{rs}}{r+s}\right)^{4a}
       \ge 1-a\,\operatorname{Var}_\mu(\log r) .                     \tag{5}
$$
末步用 $\log\cosh u\le u^2/2$ 和 $e^{-v}\ge1-v$。

## 有正距离的缺口

若 (1) 对某个 $\phi$ 不成立，由 $L\le3G^2/2$ 必有
$$
  \frac{(\phi_v,\phi_v)_{3G^2/2-L}}{(\phi_v,\phi_v)_{G^2}}
                 \longrightarrow0 \qquad(v\downarrow0).
$$
由于 $u\mapsto\int\phi(y)\phi(y+u)\,dy$ 在零附近有正下界，取 $v=C_\mu t$、$C_\mu$ 足够大，就能覆盖反演窗中全部 $(x-y)/t$ 的紧集。精确地，将差核记为 $H$，则
$$
 \begin{aligned}
      0\le \tfrac32 J_t-P_t
          &\le C t^2(\phi_v,\phi_v)_H\\
          &\le o(1)\, t^2(\phi_v,\phi_v)_{G^2}
            \le o(1)\int_0^{C'} j(tu)^2\,du .
 \end{aligned}
$$
第一步用 $w_t(y)\,dy$ 以 $(x-y)/t$ 为变量时密度至多 $Ct^2$。末步按径向积分。右端在 $L^2(d\sigma_n)$ 趋零，因为 $\|j(tu)^2\|_{L^2(d\sigma_n)}\le C(1+u^{-2\beta_n})$，对充分大的 $n$ 在 $0<u<C'$ 一致可积。这里不必假定任意相邻几档的 $j$ 有统一倍增常数。

合并 (4)、(5) 得对所有上述 $\mu$ 有
$$
    \frac94\left[1-a\,\operatorname{Var}_\mu(\log r)\right]
               \le\frac38 I_{2+2a}(\mu)+\frac12 I_{1+a}(\mu).        \tag{6}
$$
用一致有界密度的光滑内截断逼近单位球均匀概率，因对角幂小于三而可传递。此时 $r/2$ 的密度是 $12u^2(1-u)$，故 $\operatorname{Var}(\log r)=1/9+1/16=25/144$。两球交集的体积给 $d$ 的密度 $3d^2(1-3d/4+d^3/16)$，$0<d<2$。因此
$$
            I_\lambda=\frac{72\cdot 2^{-\lambda}}
                          {(3-\lambda)(4-\lambda)(6-\lambda)} .
$$
函数 $I_\lambda$ 在 $1\le\lambda<3$ 增加，其对数导数为 $-\log 2+(3-\lambda)^{-1}+(4-\lambda)^{-1}+(6-\lambda)^{-1}>0$。若 $a\le1/5$，用 $2^{-6/5}<7/16$ 得 $I_{12/5}<4$、$I_{6/5}<21/16$。故 (6) 左侧至少 $139/64$，右侧小于 $69/32$，矛盾。这证明了 (1)。

在 $N=3,4$ 适用[分离小窗](../continuation/link/boxes.md#极限顺序)时，(1) 已排除两块瓶颈。没有短距上指数条件时，[分块事件的全阶推论](window.md)提供另一条路径。本页对一般有限分量也仅排除上述二点饱和，未由此排除磁场的 W。
