# 同时选出与曲率同阶的贯穿

**有限图推导，待复核。** 沿用[单路磁词](word.md)和[抽完全部场路](bath.md)的记号。令相对角余弦为 $c$ 的两端配分为 $F(c)$，$N$ 为实色表上的 $u,v$ 贯穿数。取
$$
       A_k=\frac{F^{(k)}(1)}{F(1)}=\mathbb E(N)_k,\qquad
       T=A_1>0,\qquad A_0=1 .
$$
按有序互异的 $k$ 条贯穿加标后归一，期望记作 $\mathbb E_k$。$p$ 是只扣掉这 $k$ 条的余振幅，$q$ 是扣掉全部场路后的平方振幅。$G$ 是撤场单分量二点，$G_q$ 是全删后的零场二点，$C,M$ 是原场下的差角与和角二点。带 $p$ 上标时在只删 $k$ 条的图上仍保留原纵场和相应读数振幅。

## 二点估计

设 $k\ge1,\ A_k>0$，$\alpha_k=k A_{k-1}/A_k$。对任意 $i,j$，
$$
 \boxed{\begin{aligned}
       0\le\mathbb E_k(G-G_q)(i,j)
           &\le \tfrac12(1+\alpha_k)M_{ij},\\
       0\le\mathbb E_k(C_{ij}-C^p_{ij})
           &\le \left[\frac{5}{2(T+2)}+\alpha_k\right]M_{ij}.
 \end{aligned}}                                                     \tag{1}
$$
下文还给出和角二点及一般纵向磁词的损失。由[相对角乘积 (3)](../../../ising-to-o-n/work/lee/phase/angle.md#相对转角的零点)，每个独立 Bernoulli 参数至多为 $1/2$，故
$$
           \frac{A_k}{A_{k-1}}\ge T-\frac{k-1}2
$$
在右侧为正时成立，见[阶乘矩比较](bath.md#一个局部代价与穿越量的折中)。因此取任意 $0<\delta<2$，允许 $1\le k\le (2-\delta)T$。第一行付 $O_\delta(M_{ij})$，第二行只付 $O_\delta(k M_{ij}/T)$。与全删律的总变差比较需要较小的 $k$，这里的二点不需要这种比较。

结合[全删后的加路 (3)](bath.md#余图和加路)，$k$ 条路可等价地从随机零场图中按同图共同桥权添加。公式 (1) 第一行中的 $q$ 是把这些路也扣掉的最后图。删路前的零场二点更大，故同一损失上界也适用于删路前。允许在标出后从这 $k$ 条路中任取子族，只要仍和原图比较非负的单调损失。

## 以自由幽灵点作下界

把端点角都作为自由自旋引入，保留端子 $U,V$，例如边 $xU$ 的强度是 $u_x$。用下标 $\mathrm g$ 表示这张增广自由图。设 $L$ 为自旋与自由端点的整数角余弦的非负线性组合，且整个 $L$ 对同时旋转不变。可含常数。固定两端为零角和相对角 $\varphi$ 后，记分子为 $F(c)L(c)$。若 $L$ 是偶函数，即所有自旋一起变号后不变，此分子只依赖 $c=\cos\varphi$。则
$$
      \frac{\partial_c^k[F(c)L(c)]\big|_{c=1}}{F^{(k)}(1)}
                       \ge \langle L\rangle_{\mathrm g}.             \tag{2}
$$
确实，对每个 $m\ge0$，Ginibre 给
$$
 \langle L\cos(m(\theta_U-\theta_V))\rangle_{\mathrm g}
      \ge\langle L\rangle_{\mathrm g}
                        \langle\cos(m(\theta_U-\theta_V))\rangle_{\mathrm g}.
$$
这逐项比较 Fourier 系数。将 $\cos(m\varphi)$ 写成 Chebyshev 多项式 $\mathsf T_m(c)$，有
$\mathsf T_m^{(k)}(1)=\prod_{r=0}^{k-1}(m^2-r^2)/(2k-1)!!\ge0$，可由微分方程在一处递推。有限图给端角 Fourier 级数任意固定指数权可和，可逐项作上述微分。这里不需要阶乘矩随普通耦合单调。

取 $L=s_i\cdot s_j$。把两枚插入标腿直接互配或分别接至场端。前者给两色。后者都接同一端时因子为一，不同端时为 $c$。余图配分仍读 $c$。记 $D_{ij}$ 为插入腿分别接到不同场端的零角质量，有 $0\le D_{ij}\le M_{ij}$。微分得
$$
     \frac{\partial_c^k[F(c)C_{ij}(c)]\big|_{c=1}}{F^{(k)}(1)}
       =\mathbb E_k C^p_{ij}+
                    \alpha_k\mathbb E_{k-1}D^p_{ij}.                \tag{3}
$$
让全部 $k$ 次落在其它场路上，正好得到首项。一次落在不同端的因子 $c$ 上时，余下 $k-1$ 条贯穿按实际配偶加标。两种情形都可先抽所有标出的贯穿，得到右式。在 (3) 第二项内 $p$ 自然对应 $k-1$ 条，$k=1$ 时不扣路。

由 (2) 和增边，左侧至少为 $C_{ij,\mathrm g}\ge2G(i,j)$。右侧第一项是 $2\mathbb E_k G_q(i,j)+\mathbb E_k M^p_{ij}$，因为先抽 $k$ 条后，其余场路仍按余图纵场律抽取，再用[撤场恒等式 (2)](bath.md#余图和加路)。两项里的 $M^p,D^p$ 都至多为 $M$。这证明 (1) 第一行。

## 从自由端点恢复零角

在[纵向词测度](word.md#一枚纵向词) $\nu_I$ 下，令 $r_u,r_v$ 为直接配到两端的插入腿数，$r=r_u+r_v$，$P=\int r\,d\nu_I$。这里的 $\nu_I$ 在抽出所有涉及插入腿的路以后，积分掉其它配对，只保留抽出的路与绝对时间，余振幅记作 $a$，余图曲率为 $T_a$。交换一条旧贯穿和这些路的抽取次序，由[单路磁词 (2)](word.md#一枚纵向词)得
$$
       0\le \int (T-T_a)\,d\nu_I
          = \int\left[\Big\langle\prod_{i\in I} X_i\Big\rangle_h
                   -\Big\langle\prod_{i\in I} p_i X_i\Big\rangle_{p,h}
                 \right]d\mu_{uv,h}
          \le P/4.                                                  \tag{4}
$$
$T_a\le T$ 逐路成立，由两标签相位单调性。这里 $p$ 只删右侧的一条贯穿。

写 $H_a(c)=F_a(c)/F_a(1)$，$H=H_{\mathbf1}$，对相对角取均匀平均用横线。由[实相位的增边比较](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)，$H_a(c)\ge H(c)$，由[自由端的角响应 (2)](../../../ising-to-o-n/work/lee/phase/angle.md#定理)，
$$
                 \overline{c H_a}/\overline{H_a}
                             \ge T_a/(T_a+2).
$$
因而 $C_{ij,\mathrm g}$ 的直接互配和同端贡献均至少为其零角质量。不同端贡献至少为在相应插入路上积分 $T_a/(T_a+2)$。对两腿 $\nu_{ij}$ 有 $P=2M_{ij}$，所以
$$
 \begin{aligned}
  C_{ij}-C_{ij,\mathrm g}
     &\le\int_{\text{接不同端}}\frac{2\,d\nu_{ij}}{T_a+2}\\
     &\le\frac{2M_{ij}+\int(T-T_a)d\nu_{ij}}{T+2}
        \le\frac{5 M_{ij}}{2(T+2)} .
 \end{aligned}
$$
再用 (2)、(3)，得到 (1) 第二行。

## 任意纵向词

令 $n=|I|\ge1$，$B=\langle\prod_{i\in I}X_i\rangle_h$。顶点按标号计重数。$B^p$ 是余图相应量，$\nu_I,P$ 如上。则
$$
 \boxed{\quad
 \mathbb E_k(B-B^p)\le P\left[
       \frac{1+n/8}{T+2}+
       \frac12\sum_{\ell=1}^{\min(k,n)}
              \binom k\ell (n-1)_{\ell-1}\frac{A_{k-\ell}}{A_k}
                                     \right].
 \quad}                                                             \tag{5}
$$
证明取
$$
   L=\tfrac12\prod_{i\in I}\cos(\theta_i-\theta_U)
        +\tfrac12\prod_{i\in I}\cos(\theta_i-\theta_V).
$$
展开为整数角余弦正和后 (2) 适用。每组插入路的额外权为 $(c^{r_u}+c^{r_v})/2$。对自由端角平均，$1-c^l\le l(1-c)$ 且 $\overline{c^l H_a}\ge0$，后者用非负 Fourier 系数。故
$$
 B-\langle L\rangle_{\mathrm g}
       \le\int \frac{r\,d\nu_I}{T_a+2}
       \le\frac{P+(n/2)\int(T-T_a)d\nu_I}{T+2}.
$$
对 (2) 的分子求导，未落在额外权上时给 $\mathbb E_k B^p$。有 $\ell\ge1$ 次落在额外权上时，系数至多
$r(n-1)_{\ell-1}/2$，其余贯穿先抽出 $k-\ell$ 条。须注意余图中 $\int r\,d\nu_I$ 的值未直接证明单调。下面给出该处用到的比较。

对指定插入腿 $i_a$，其实际接场的质量是
$$
     \Big\langle X_{i_a}\prod_{b\ne a}X_{i_b}\Big\rangle_h
         -\sum_{b\ne a}
           \Big\langle Y_{i_a}Y_{i_b}
                       \prod_{c\ne a,b}X_{i_c}\Big\rangle_h.
$$
第二项中两枚横色必定互配。逐项按 $z_i=e^{\mathrm i\theta_i}$ 及其共轭展开，符号表 $\sigma\in\{\pm1\}^n$ 的系数为
$2^{-n}(1+\sum_{b\ne a}\sigma_a\sigma_b)$。对全部 $a$ 相加，系数恰为 $2^{-n}(\sum_a\sigma_a)^2\ge0$。所以 $P$ 是带场整数角余弦的非负和，含读数振幅，删路后不增。这样附加导数项都可用原图的 $P$，合用 (4) 即得 (5)。

因此固定 $n$ 及 $0<\delta<2$，在 $1\le k\le (2-\delta)T$ 时，损失至多为 $C_{n,\delta} kP/T$。取 $n=2$ 时 $2B=C_{ij}+M_{ij}$，两项分别单调，得到同号荷自身的相对损失界。取 $n=1$ 得单点磁化的相对损失界。所有估计还可按原图上预定的非负表求和。这些结论控制已经选出的整批路，未给每条路在一个中段磁窗上造成损失的下界。
