# 固定对数幂精度上的整盒分离

[整盒分离证明](separation.md)还可以保留 $\Gamma_R$ 的显式多项式损失。沿同一模型及单尺度增长，记 $\Gamma=\Gamma_R$，这里仅要求
$$
                   H\le R,\qquad H/\Gamma^{10}\longrightarrow\infty .
$$
于是可取 $T$ 满足 $\Gamma^6\ll T\ll H^{3/5}$，两个比值要求趋于无穷。则有确定事件 $E_R$ 使
$$
 \boxed{\qquad
         P_H(E_R)\to1,\qquad Q_H(E_R)
                    \le \exp(-c H^2/T^{10/3}) .
          \qquad}                                                   \tag{1}
$$
同样的量级下界也适用于 $D_{\rm KL}(P_H\Vert Q_H)$ 以及相对 Fisher 信息。若 $A_R\lesssim\log^d(2R)$，取 $H=\log^p(2R)$，$p>40d+15$ 即可。仍不需要磁场高斯反设。这里的幂次只是充分条件。

## 保留小盒损失

照该文[选半径的步骤](separation.md#较小盒子的半径)，写
$$
      L\asymp R(T/H)^{2/3},\qquad
      \rho=\ell/L\in[c A_R^{-2},1],\qquad
      H_0=H X_\ell/X_R,\qquad
      n=(H_0/\Gamma_\ell)^{2/3}.
$$
因为 $X_\ell\gtrsim L\sqrt\ell/A_R$，有
$$
   c T\sqrt\rho/A_R^2\le H_0\le C T\rho^{3/2},\qquad
   c (T\sqrt\rho/(A_R^2\Gamma))^{2/3}\le n\le C T^{2/3},\qquad
                m\asymp(H/T)^2\rho^{-3}.
$$
$H_0/\ell\lesssim T^{1/3} H^{2/3}\sqrt\rho/R\to0$，且 $n\to\infty$，足以使用该文的局部读数。于是
$$
          \frac{m}{n^2}\gtrsim H^2/T^{10/3}\to\infty ,
    \quad
          \frac{H^2\log(2R)}{m n^4}
             \lesssim T^{-2/3}A_R^{16/3}\Gamma^{8/3}\log(2R)
             \le C(\Gamma^6/T)^{2/3}.
$$

## 截断与检测事件

令 $\eta=(\Gamma^6/T)^{1/3}\to0$，将该文[谱投影](separation.md#投掉最大的协方差方向)的阈值改为 $K=\eta n^2$，仍趋于无穷。$B_0$ 是 $B$ 保留不超过 $K$ 的谱段。被删部分在 $m^{-1}\mathbb E|V\cdot(I-\Pi)y|$ 中的费用至多
$C\sqrt{H^2\log(2R)/(m K n^2)}=O(\sqrt\eta)$，导数项在除以 $m$ 后的一阶绝对矩至多 $C K/n^2=C\eta$。故仍有
$$
           Z=V\cdot\Pi y-\operatorname{tr}(B_0 D V)\ge c m
$$
的真实概率趋一。由该文 (5) 的一、二阶导数矩，另有
$$
           \mathbb E_{P_H}(\|V\|^2+\|D V\|_{\rm HS}^2)
                             \le C m/n^2 .
$$
取 $E_R$ 为两个条件同时成立的事件，即 $Z\ge c m$ 及 $\|V\|^2+\|D V\|_{\rm HS}^2\le m/(\eta n^2)$。真实概率仍趋一。

用[同一变量代换](separation.md#匹配高斯下的指数尾)，步长改为 $\delta=1/n^2$。因全空间上 $\delta K\|D V\|_{\rm op}\lesssim\eta/\sqrt n$，逆映射仍存在。在 $E_R$ 上，代换后的高斯对数密度比计入行列式后至少为
$$
           c\delta m-C\delta^2 K^2 m/(\eta n^2)
                           \ge c' m/n^2 .
$$
只在 $E_R$ 上积分就得到 (1)。最后用该文的得分分部积分及 $\mathbb E_{P_H}\|B_0 V\|^2\lesssim K^2 m/n^2$，得到相对 Fisher 信息至少为 $c m n^2/K^2\ge c m/n^2$。
