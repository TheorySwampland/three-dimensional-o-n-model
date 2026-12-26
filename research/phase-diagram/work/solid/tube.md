# 随机线附近小幅削弱的平均损失

研究推导，待复核。三维最近邻零场 XY。将[真空配分比检验](real.md)用于保持正号的改动，在有[严格幂](../xy/endpoint.md#结论)的温度可验证所需的任意固定阶矩。对横移和形状都随机的一条线，把固定宽度邻域中的所有键同时削弱一个小定值。在假设开温带中几乎每个温度，二点相对损失的期望至多为 $C_\epsilon R^{-2+\epsilon}$。也允许更宽且随距离衰减的改动。

## 线和权重

取 $1<p<3/2$ 为普通点积的严格幂，固定 $3-p<\tau<2$。写
$$
          a=2p-2\in(0,1),\quad b=2\tau-2\in(0,2),\quad
                \rho=a+b>2 .
$$
在 $Q_{AR}$ 内对每条键 $e$ 取一个固定端点 $(w_e,z_e)\in\mathbb Z^2\times\mathbb Z$。取[随机斜率](rough.md#允许的斜率) $h=(h_1,h_2)$，按上述 $\rho$ 选 $\delta$，可附加该页条件 (1)。横移 $U$ 独立且在一个边长 $R$ 的正方形内均匀。置
$$
          \gamma(z)=U+h(z),\qquad d_e=|w_e-\gamma(z_e)|_\infty .
$$
对两种权 $u_e$ 分别规定指数 $s$，
$$
       u_e=\mathbf1_{\{d_e\le B\}},\quad s=2,
       \qquad\text{或}\qquad
       u_e=(1+d_e)^{-\tau},\quad s=\tau .
$$
$B$ 为任意固定常数。也允许把 $u_e$ 换成任意介于零与上述值之间的量，可依赖整条线。

取自由盒原耦合 $J_e\in[J_*,\beta_c]$，$J_*>0$，不随线改变。令 $q$ 为中性整数荷且 $\|q\|_1\le k_0$，$F=c_J(q)$，$b_e=J_e\partial_{J_e}\log F$。乘数表 $v$ 的检验量为
$$
        D(v)=Z_{Jv}(0)/Z_J(0),\qquad Q(v)=c_{Jv}(q)/F .
$$
对每个固定整数 $m\ge2$，存在 $\lambda_*>0$，使当 $v_e=\exp(-\lambda u_e)$ 且 $0\le\lambda\le\lambda_*$ 时有
$$
 \boxed{\begin{aligned}
      \mathbb E_\gamma[ u_e\partial_{v_e}Q(v)]
               &\le C_m R^{-s} b_e^{1-1/m},\\
      0\le\mathbb E_\gamma[1-Q(v)]
               &\le C_m \lambda R^{-s+3/m}
                         \left(\sum_e b_e\right)^{1-1/m}.
 \end{aligned}}                                                      \tag{1}
$$
常数允许依赖 $k_0,J_*,A$ 及上述线和权的固定参数。左侧的导数先对乘数表取偏导，再在所给随机表处求值。把首式的外乘 $u_e$ 改成一时右侧去掉 $R^{-s}$ 也成立。

假设 $\beta_\chi<\beta_c$，取 $x=0,y=4Re_1$，$A$ 充分大，二进 $R$，原盒强度同为 $\beta$。对开温带中几乎每个 $\beta$，$q=n(x-y)$，$n$ 为固定正整数，有 $\sum_e b_e\le C_{\beta,n}\log^3(2R)$，见[对数积分](real.md#沿每条键从一到负一)及[高荷下界](meeting.md#任意阶的归一)。因此任给 $\epsilon>0$，选定 $m>3/\epsilon$，在相应固定小强度内，平均相对损失为 $O_{\beta,n,\epsilon}(\lambda R^{-s+\epsilon})$。

## 两条线的真空费用

令 $P(t)=\log D(\exp(-t))$，$t_e\ge0$。由[普通带荷配对上界](vacancy.md#报告之后的单边核)与 Ginibre，
$$
  0\le\partial_e\partial_f P(t)\le
        C(1+|z_e-z_f|+|w_e-w_f|_\infty)^{-2p} .
$$
确实异键处左侧是改后两键强度乘两键余弦的协方差，至多为两个交叉配对积的常数倍。改后点积受全格 $\beta_c$ 点积控制。对角多一项该键的强度乘余弦均值，也有界。故对 $m$ 份线和相应乘数表，
$$
     \frac{D(\prod_i v_i)}{\prod_i D(v_i)}
       \le \exp\left(C\lambda^2
                   \sum_{i<j} I(\gamma_i,\gamma_j)\right),\qquad
     I(\gamma,\gamma')=
      \sum_{z,z'}\frac{(1+|z-z'|)^{-a}}
       {(1+|z-z'|+|\gamma(z)-\gamma'(z')|_\infty)^b}.                  \tag{2}
$$
对 $P(\sum_i t_i)-\sum_iP(t_i)$ 逐一新增一项作双积分即可。为核对横向求和，先将两权各用距线的 $-\tau$ 次幂控制。这两个平面核的离散卷积至多为 $C(1+|v|_\infty)^{-b}$，其中 $v$ 为两核中心之差。按相距 $|v|_\infty$ 的一半以内两个区域及其余二进环求和即得，因为 $\tau<2<2\tau$。再令 $d=1+|z-z'|,\ V=\gamma(z)-\gamma'(z')$，用
$$
   \sum_{w\in\mathbb Z^2}
        (d+|w|_\infty)^{-2p}(1+|V-w|_\infty)^{-b}
                         \le C d^{-a}(d+|V|_\infty)^{-b}.
$$
当 $|V|_\infty\le2d$，分 $|w|_\infty\le4d$ 与其外求和。否则在 $|V-w|_\infty\ge |V|_\infty/2$ 用首核总质量 $C d^{-a}$，其余部分至多 $C|V|_\infty^{2-2p-b}$。第一因子的 $d^{-a}$ 保留了两条线横向相隔很远、纵向高度却接近时的贡献。

## 钉住一个高度

给定任意第二条位置列 $\gamma'$，第一条先去掉位移条件并钉在高度 $z_0$ 及任意位置 $v$，即 $\gamma(z)=v+h(z)-h(z_0)$。有仅依赖固定参数的 $c>0$，使
$$
                 \sup_{v,z_0,\gamma'}\mathbb E_h e^{c I(\gamma,\gamma')}
                                     <\infty.                        \tag{3}
$$
这是[到预定线的费用](contact.md#到另一条预定线的费用)的带两个指数的情形。对固定 $z=j$，将 (2) 中求和于 $z'$ 的值记为 $V_j$，逐点有 $V_j\le C$。沿 $z_0\le i<j$ 给出第一条线至 $i$ 的全部位置后，$\gamma(j)$ 的条件密度至多 $C r^{-2}$，$r=(j-i)^{1-\delta}$，由完整二进块的独立斜率得到。$|z'-j|>r$ 的和至多 $C r^{1-\rho}$。其余项用
$$
    \mathbb E[(1+|\gamma(j)-\gamma'(z')|_\infty)^{-b}
                \mid \gamma(z_0),\ldots,\gamma(i)]\le C r^{-b}
$$
及 $\sum_{|z'-j|\le r}(1+|z'-j|)^{-a}\le C r^{1-a}$，同样得 $C r^{1-\rho}$。该上界关于 $j-i$ 可和。将正向部分各次矩的指标按序排列，最大指标先取条件期望，得 $l$ 次矩至多 $l! C^l$。反向同理，用 Cauchy 结合两向即得 (3)。

给定 $e$，每份以 $z_0=z_e$ 作换元 $v=U+h(z_e)$，这时线即是上述钉住形式。由斜率有界，所有可能的 $v$ 都在一个确定边长 $C R$ 的正方形内。积分掉 $U$ 的密度因子为 $R^{-2}$。对 $m$ 份线先在这些确定正方形上积分，舍去原横移支撑及位移条件，后者只付常数。对固定横移后的各 $v$，$u_e$ 有只依赖 $v$ 的指定上界。由 (2)、(3) 及所有点对上的 Hölder，取 $\lambda_*$ 充分小，得到
$$
  \mathbb E\left[
    \prod_{i=1}^m u_{i,e}
        \frac{D(\prod_i v_i)^2}{\prod_i D(v_i)^2}\right]
                                    \le C_m R^{-ms}.                 \tag{4}
$$
因为每个 $v$ 的权重上界在确定正方形内积分至多 $C R^{2-s}$。同理没有外乘权重时右侧为常数。

## 传给二点响应

按[固定乘数表 (2)](real.md#固定乘数表)，写 $k$ 为 $q,0$ 两份合计无向表，$Y_e$ 为均匀定向的净流均值平方除以 $k_e$，$k_e=0$ 时置零。对该表取期望记为 $\mathbb E$。有 $0\le Y_e\le k_e$，$\mathbb E Y_e=b_e$，且
$$
 \mathbb E_\gamma [u_e\partial_{v_e}Q(v)]
      =\mathbb E[Y_e T_e],\qquad
 T_e=\mathbf1_{\{k_e>0\}}\mathbb E_\gamma[u_e v^{k-\mathbf1_e}/D(v)^2].
$$
在任意非负乘数表 $w\le1$ 上，
$\mathbb E[k_e w^{k-\mathbf1_e}]\le C D(w)^2$，其中 $k_e=0$ 项为零。这是[真空与有源配分乘积的导数](real.md#固定乘数表)，对一般 $q$ 使用 $c_{Jw}(q\pm e)\le c_J(q\pm e)\le C c_J(q)$ 即可，后一式用[移动有限个单位荷](../../../ising-to-o-n/work/infrared/sharpness/charge.md#移动有限个单位荷)。因 $m$ 份外权相乘后所用的表恰为 $w=\prod_i v_i$，(4) 给 $\mathbb E[k_e T_e^m]\le C_m R^{-ms}$。因此
$$
      \mathbb E[Y_e T_e]\le b_e^{1-1/m}
                   (\mathbb E[k_e T_e^m])^{1/m}.
$$
这是 (1) 首式。再按 $\lambda$ 积分，额外乘数 $v_e\le1$ 可略去，按键求和并用 Hölder 即得第二式。

(1) 不需要对给定线后的全盒温度导数作假设。原图必须先固定。若随着线移动，背景已经带有同一线决定的反号或其它削弱，则 (2) 的正耦合比较或 (4) 的独立取样步骤需要另证。
