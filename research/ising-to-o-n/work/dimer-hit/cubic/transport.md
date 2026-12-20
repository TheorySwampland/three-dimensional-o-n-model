# 角权根的质量向左移动

## 结论

接续[两端角权的拆分](slope.md)。以下 $x=1+t\in[0,2]$，$m=\mathbb E_\nu x$，$\rho=x\nu/m$，$\tilde\rho=(2-x)\nu/(2-m)$。分别在两个通道取
$$
 \begin{array}{c|c|c|c}
    &\rho_*&D_*& h_r^*\\ \hline
     +&\rho&D&(2-x)/(x+r)\\
     -&\tilde\rho&-\tilde D&-x/(x+r).
 \end{array}
$$
统一用正质量 $c(f)=-\operatorname{Cov}_{\rho_*}(x,f)$，仅要求它在所用的单根函数上为正。记
$$
           B(r,s)=\frac{D_*(h_r^*,h_s^*)}{c(h_r^*)c(h_s^*)}.
$$
设端点总角权有若干根因子 $x+r$，$r>0$，重根按出现次数标记。只在这一节先取有限个因子，令
$$
       F=\sum_r h_r^*,\qquad
       C=c(F),\qquad
       \mu_r=c(h_r^*)/C,\qquad d_\mu(r)=\sum_s B(r,s)\mu_s .
$$
由[总导数恒等式](slope.md#总导数的恒等式)及[差通道的版本](slope.md#差通道的拆分)，各 $d_\mu(r)$ 都非负。

**定理。** 若 $\eta$ 是同一组标号上的另一个概率分布，且其参数 $r$ 在随机次序上不大于 $\mu$ 下的参数，即对每个实数 $a$ 有
$\eta\{r>a\}\le\mu\{r>a\}$，则对任意实数 $z_r$，
$$
               \boxed{\quad
      \sum_{r,s}\eta_r\eta_s B(r,s)z_rz_s
                \le\sum_r\eta_r d_\mu(r)z_r^2 .
                        \quad}                                       \tag{1}
$$
右侧的 $d_\mu$ 始终按原分布计算。取 $\eta=\mu$ 就是[多份拆分](slope.md#任意多份的拆分)。这里允许在保持每组质量的前提下，分别把各组的根向较小参数倾斜。对一般逐坐标不减的对称核，单凭行和非负无法这样移动质量。

## 正测度表示

两个通道各自固定后，仅用本通道的期望 $E=\mathbb E_{\rho_*}$。设
$\xi=Ex,\ \sigma^2=E(x-\xi)^2$，对 $u_r=1/(x+r)$ 置
$$
       U_r=\frac{u_r-Eu_r}{c(u_r)},\qquad
       U_\infty=-\frac{x-\xi}{\sigma^2}.
$$
由 $D,\tilde D$ 的定义及减去常数的不变性，
$$
       B(r,s)=b_0+E[(x-m)U_r U_s],
$$
其中 $b_0$ 在和通道为 $1/Q(1,1)$，在差通道为 $-1/\tilde Q(1,1)$。这一统一公式用到了 $\tilde x-\tilde m=-(x-m)$，且两个通道的 $h_r^*$ 都是 $u_r$ 的正倍数加常数。

令 $P$ 为 $L^2(\rho_*)$ 到 $\{1,x\}^\perp$ 的正交投影。在该子空间上用 $T$ 表示乘以 $x$ 后再投影，故 $0\preceq T\preceq2I$。设 $b=-P(x U_\infty)$。因为 $U_r-U_\infty$ 在此子空间内，且 $(x+r)U_r$ 是一次函数，得到
$$
                      U_r=U_\infty+(T+r)^{-1} b .
$$
取 $\beta$ 为 $T$ 在向量 $b$ 上的谱测度，置 $A_r(t)=1/(r+t)$。展开上式得
$$
 \boxed{\quad
 B(r,s)=B_\infty-
    \int_{[0,2]}[A_r(t)+A_s(t)+(m-t)A_r(t)A_s(t)]\,d\beta(t),
 \quad}                                                              \tag{2}
$$
其中 $B_\infty=b_0+E[(x-m)U_\infty^2]$。这是正测度，且不依赖两个参数。特别地，单调性也可从 (2) 看出，因为
$1+(m-t)A_s(t)=(m+s)/(t+s)>0$。


## 移动质量的证明

在本节，对函数 $u$ 用 $\mu u,\eta u$ 表示相应的积分。写
$$
       Z=\eta z,\qquad \omega=z\eta-Z\mu.
$$
则 $\omega$ 总质量为零，(1) 的右侧减左侧为
$$
         \eta[d_\mu(z-Z)^2]+Z^2(\mu d_\mu-\eta d_\mu)
                       -\sum_{r,s} B(r,s)\omega_r\omega_s .           \tag{3}
$$
取 $r_*$ 为全部标号中最小的参数。对固定 $t$，暂写 $A=A_\cdot(t)$，
$a=A_{r_*}(t)$，$b_t=1+(m-t)\mu A>0$。由随机次序有
$\eta A\ge\mu A$。代入 (2)，(3) 等于
$$
 \begin{aligned}
  &d_\mu(r_*)\eta[(z-Z)^2]\\
  &\quad+\int \left\{
      b_t\big[\eta((a-A)(z-Z)^2)+Z^2(\eta A-\mu A)\big]
                     -(t-m)(\omega A)^2\right\}\,d\beta(t).
 \end{aligned}                                                       \tag{4}
$$
$t\le m$ 时花括号显然非负。若 $t>m$，在
$$
                \omega A=\eta[(A-a)(z-Z)]+Z(\eta A-\mu A)
$$
上用带权 Cauchy 不等式得到
$$
      (\omega A)^2\le(a-\mu A)
              \big[\eta((a-A)(z-Z)^2)+Z^2(\eta A-\mu A)\big].
$$
而 $(t-m)(a-\mu A)\le b_t$ 正是 $(t-m)/(r_*+t)\le1$。故 (4) 非负即得 (1)。

证明只用 (2) 和 $d_\mu(r_*)\ge0$。对于所用的有限根乘积，假定 $Q(1,1)>0$、$\tilde Q(1,1)<0$，即足以按[总导数恒等式](slope.md#总导数的恒等式)取得此符号。用实际角权的实根逼近时，这两个严格符号在充分靠后的近似上自动成立。

## 分组比较

将根分成若干组，记 $F_i=\sum_{r\in i} h_r^*$。对每一组，取
$$
           f_i=\sum_{r\in i} a_{ir} h_r^*+\mathrm{const},
              \qquad a_{ir}\ge0,\quad
          a_{ir}\text{ 在本组中随 }r\text{ 不增}.
$$
设 $c(f_i)>0$。则对任意实系数 $v_i$，
$$
 \boxed{\quad
    D_*\left(\sum v_i f_i,\sum v_i f_i\right)
       \le \sum_i v_i^2\,\frac{c(f_i)}{c(F_i)} D_*(f_i,F).
 \quad}                                                              \tag{5}
$$
确实，对第 $i$ 组各质量乘 $a_{ir} c(F_i)/c(f_i)$，组内总质量不变。因乘数不增，这是向小参数的随机移动。令 $z_r=v_i c(f_i)/c(F_i)$ 在组内为常数，在 (1) 中代入并乘 $C^2$ 即得 (5)。部分组不参与测试时，可不动这些质量并取 $z_r=0$。

作为应用，取[两边路径的条件均值](balance.md#每条路径的余项)中每个点的单点角权 $H(Z)$ 作一组。函数 $l(Z)$ 在和通道的展开系数为 $1/[ab(2+r)]$，在差通道为 $1/(ab r)$，均随 $r$ 不增。故 (5) 可用于每个点的整个条件均值，不必按极点各自支付。可同该文一样先截到有限组有限个根，再令极限回到原积分。额外两端角权也可作为不测试的组。
