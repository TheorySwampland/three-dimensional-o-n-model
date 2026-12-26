# 从全格真空净流恢复整条化学势压强曲线

**条件定理，研究推导待复核。** 取[自由横宽一致逼近](width.md)的零场三维 XY，假定临界标准柱曲率一致有界。$R\ge1$，$0<b\le\beta_\chi$，物理增压 $\mathcal G_R(s)=R^3 g_b(s/R)$。仅在格距 $1/R$ 的**全格自由态**读一分量紧支真空净流 $X_R$。下面的恢复先后两次放大测试支撑，不用周期识别、边界场或磁插入。

记 $Q_A=(-A,A)\times(-1,1)^2$，$A\ge16$，$0<\epsilon<1/20$。取任意 $f_{A,\epsilon}\in C_c^\infty(Q_A)$，$|f_{A,\epsilon}|\le1$，且在
$$
         |x|\le A-1,\quad
         \epsilon\le |y|\le1-\epsilon,\quad |z|\le1-\epsilon
$$
时等于 $\operatorname{sign}(y)$。设
$$
        P_R(A,\epsilon,L,s)=
            \frac1{8A L^3}\log\mathbb E
                   \exp\{s X_R(f_{A,\epsilon}(\cdot/L)e_x)\}.
$$
则对每个 $S<\infty$，
$$
 \boxed{\quad
    \lim_{\substack{A\to\infty\\ \epsilon\downarrow0}}
    \limsup_{L\to\infty}
    \sup_{\substack{R\ge1,\ 0<b\le\beta_\chi\\ |s|\le S}}
        \left|P_R(A,\epsilon,L,s)-\mathcal G_R(s)\right|=0 .
           \quad}                                                     \tag{1}
$$
特别可事先指定 $A=n,\epsilon=1/n$，$n\ge 21$，及相应的光滑切口。$\mathcal G_R$ 是[固定格距时先送时间再送自由横宽](../../../ising-to-o-n/work/lee/potential.md#无限柱和横向平铺)的量，(1) 允许先沿所给列取真空流的连续极限。

## 反射帽可占任意固定比例的横宽

使用[长方环管](rectangle.md#两种直段的组合)的 $D_1,D_2,w$ 和绕数 $W$。取 $0<\eta<1/10$，$w$ 为充分大的四倍整数，$D_1,D_2\ge64w$。只要 $r$ 为正整数且 $4r\le(1-\eta)w$，对**所有整数荷**有
$$
 \boxed{\quad
       \Pr(W=q)\ge c_\eta
              \exp\big\{-[4(D_1+D_2)+Cw]E_q(r)\big\}.
                  \quad}                                             \tag{2}
$$
常数不依赖 $q$。这里仅需 $0<b\le\beta_\chi$。

先看单个方环管扇区，半边长 $D$。在[两枚反射帽](annulus.md#两个反射帽与有荷测试向量)中把测试面改为
$$
     x=\pm(D+\lfloor(1-\eta/2)w\rfloor),\qquad
                    |y-D|, |z|\le 4r .
$$
距相应斜面至少 $c\eta w$。两面间整个直柱仍在延长图中。截面到斜面之间的固定端曲率，按直径 $c'\eta w$ 的贴片比较，常数只需依赖于 $\eta$。因此同一带荷帽测试向量给扇区核的范数下界
$$
       \|K_q\|\ge c_\eta e^{-2(D+w)E_q(r)}\|K\|_{\rm HS} .
$$
只在此式使用扩大后的测试面。删中央边对总范数的比较不变。

再用[长方形交替的两个核](rectangle.md#两种直段的组合)，
$$
       A_i=B^*P^{\ell_i} B,\quad
       \ell_i=2(D_i-w-1),\quad
       A=B^*P^{(\ell_1+\ell_2)/2}B,\quad u=\|B^*\psi\|^2 .
$$
$P$ 为半宽 $w$ 自由横截面的归一转移，$\psi$ 为中性首向量。按[两端帽比较](pipe.md#在一段直柱两端加铁磁网络)，$\operatorname{Tr} A_i\le C u$。在荷 $q$ 上限制后，以下省略荷下标。由 $P$ 非负自伴，
$$
                   \begin{pmatrix} A_1&A\\ A&A_2\end{pmatrix}
                                         \succeq0 .
$$
于是
$$
               \|A_1^{1/2}A_2^{1/2}\|\ge\|A\| .
$$
为证，取 $D_\delta=A_2+\delta\,\mathrm{Id}$，$\delta>0$。由 Schur 补，
$$
      A D_\delta^{-1} A \preceq A_1
             \preceq\|D_\delta^{1/2}A_1 D_\delta^{1/2}\|D_\delta^{-1}.
$$
在 $A$ 的最大特征向量上取值，再令 $\delta\downarrow0$ 即得。因而带荷四段迹
$$
              \operatorname{Tr}((A_1 A_2)^2)
                       =\|A_1^{1/2}A_2^{1/2}\|_4^4\ge\|A\|^4 .
$$
若中间长度为奇数，向上取至下一偶数只会使 $A$ 变小。对相应方环扇区使用刚证的反射帽下界，总核除去相同直段首值幂后 Hilbert–Schmidt 范数至少 $u$，因为保留中性首态得到 $|B^*\psi\rangle\langle B^*\psi|$。未分荷的四段总迹至多 $C u^4$，故相除得 (2)。这一比较保留了长边和短边上荷能量的完整系数。

## 在一个盒内填入长方环管

由[一般紧支窗的局部上界 (4)](width.md#一致逼近与非均匀长波上界)，$P_R\le\mathcal G_R(s)+o_L(1)$。以下只证反向。可设 $s\ge0$。固定 $\rho\in(0,1)$、上节的 $\eta$ 及大常数 $K$。取
$$
     r=\lceil K R\rceil,\qquad
     w=4\lceil r/(1-\eta)\rceil,\qquad
     a=\lceil 2(1+\eta)w\rceil,\qquad W_0=8r+1 .
$$
此时 $W_0/a\ge1-C\eta-C/K$。在格点上让
$$
 \epsilon LR\le D_2\le(1-\epsilon)LR,\qquad
 D_1=\lfloor(A-2)LR\rfloor+D_2,\qquad
                        |k|\le(1-\epsilon)LR .
$$
$D_2,k$ 各自在允许的整数中从最小值开始以 $a$ 为间距取样。每个 $(D_2,k)$ 给出一只中心高度为 $k$、水平中心为零的长方环管。各管不交，管数至少为
$$
          \big[2(1-2\epsilon)(1-\epsilon)-o_L(1)\big](LR/a)^2 .
$$
此后 $o_L(1)$ 均在其它几何参数及 $K,\rho$ 固定下，对 $R,b,|s|\le S$ 一致。因最短半边也至少为 $\epsilon LR$，(2) 可同时用于所有管。

取绕向使中央矩形在格距 $1/(LR)$ 时读得环量 $\Phi=4D_1/(LR)$。这是精确值，因为两长边处在各自的平顶区，短边的 $dx$ 为零。用 $Y=\sum\Phi W$ 记全部管的读数之和，配分先取只含这些互不相连的自由管的图。对任意 $q\ge0$，一只管在 $\rho s L Y$ 中的对数贡献至少为
$$
         \frac{4D_1}{R}\rho s q
             -[4(D_1+D_2)+Cw]E_q(r)-C_\eta .
$$
令 $B=4(D_1+D_2)+Cw$。对充分大 $L$ 有 $4D_1/B\ge1-3/A$。故取 $s'=\rho(1-3/A)s$，对 $q$ 优化，得到一管的下界
$$
        \frac{B W_0^2}{R^3}\mathcal G_{R,r}(s')-C_\eta
         \ \ge\ 4(A-3)L\frac{W_0^2}{R^2}\mathcal G_{R,r}(s')-C_\eta .
$$
此处可使用任意大荷的 (2)，无须先估最佳荷。所有管相加后，$C_\eta$ 的费用只占 $O_{K,\eta}(L^2)$。

## 消去各管内的余测试

在格距 $1/(LR)$ 上按[方周的闭一形式校准](cubic.md#从三维窗减去每个管的闭一形式)，把只在并图上的 $X_{LR}(f_{A,\epsilon}e_x)$ 写成 $Y+X_{LR}(H)$。长方周的最短边有固定正下界，角处沿用同一梯度延拓。为使各余测试的延拓互离，取到中央矩形的最大坐标距离作切口，在距离至多 $w/(LR)$ 时为一，超过 $(1+\eta/2)w/(LR)$ 时为零。管中每条格边都落在前一邻域，两个不同矩形的距离至少 $a/(LR)$。切口的 Lipschitz 常数至多 $C LR/(\eta w)$，所乘余测试上确界至多 $C w/(LR)$。所以合并后对固定 $1/2<\alpha<1$ 有
$$
                 \|H\|_{C^{0,\alpha}}\le C L^{\alpha-1}.
$$
常数允许依赖 $f_{A,\epsilon},K,\eta$。由[自由子图指数界 (3)](cubic.md#上界及测试的延拓)，
$$
       \log\mathbb E e^{-\rho s L X_{LR}(H)/(1-\rho)}
                                 \le C_{\rho,S} (1+L^{3\alpha}).
$$
格距倒数为 $LR$，故剂量限制对所有 $R\ge1$ 统一成立于充分大的 $L$。将 $\rho s L Y$ 分成指数 $\rho$ 权重的 $s L X_{LR}(f_{A,\epsilon}e_x)$ 和余下权重的负余测试，用 Hölder，再把原测试按统一线积分补回全格。由[纯虚增边](../../../ising-to-o-n/work/lee/potential.md#纯虚偏移的单调性)及非负增压，
$$
        P_R(A,\epsilon,L,s)\ge
          \left(1-\frac3A\right)
           (1-2\epsilon)(1-\epsilon)
             (W_0/a)^2\,\mathcal G_{R,r}(s')-o_L(1).
$$
先令 $L\to\infty$，再由[一致横宽逼近 (1)](width.md)送 $K\to\infty$。令 $\rho\uparrow1,\eta\downarrow0$，最后 $A\to\infty,\epsilon\downarrow0$，紧剂量上的一致 Lipschitz 给 (1)。

## 连续极限唯一决定热力学曲线

取 $R\to\infty$，允许 $b=b_R$。假如上述一分量真空净流有共同分布极限 $X$，则**同一列**的 $\mathcal G_R$ 在紧剂量区间上一致收敛，且
$$
  \boxed{\quad
     \mathcal G(s)
      =\lim_{n\to\infty}\limsup_{L\to\infty}
            \frac1{8n L^3}\log\mathbb E
                  e^{s X(f_{n,1/n}(\cdot/L)e_x)} .
         \quad}                                                      \tag{3}
$$
内层也可以改成下极限，只取整数 $L$ 即可。事实上任取 $\mathcal G_R$ 的局部一致收敛子列，对每个固定 $n,L,s$，按[体积窗指数界](cubic.md#上界及测试的延拓)可把实指数矩传到 $X$。用 (1) 得 (3)，与子列无关。紧区间一致有界、凸性给预紧性，故整列收敛。仅需这些可数个单窗的边际弱极限，毋须先知一切混合矩。

若 $\beta_\chi/2\le b_R\le\beta_\chi$，由[缩放零区 (2)–(3)](../thermal/chemical.md#先取格距极限)，$R m_{\rm ax}(b_R)$ 有扩展实数极限，恰为 $\sup\{s\ge0:\mathcal G(s)=0\}$。这也覆盖物理质量事先未作上界的情形。若给连续一分量场作空间放缩 $X^\lambda(f)=\lambda^{-1} X(f(\cdot/\lambda))$，则由 (3) 及实数 $L$ 的公式，其曲线为 $\mathcal G^\lambda(s)=\lambda^3\mathcal G(s/\lambda)$。特别在临界温度，若此场有所有正倍数的尺度不变性，则必有
$$
                       \mathcal G(s)=c_*|s|^3,\qquad 0<c_*<\infty .
$$
正下界由[临界化学势下界 (1)](../thermal/chemical.md#零区外的统一下界)给出。没有从尺度不变性以外的输入证明所有临界列共享同一个 $c_*$，一般非均匀窗也只用[局部压强上界 (4)](width.md#一致逼近与非均匀长波上界)。
