# 只用两枚联合纪录的真二荷中介范数

**研究推导，待复核。** 在[裂腿小值集](scarce.md)的三维临界自由 XY 取 $s,R$ 为两枚联合纪录，$s/R$ 充分小，点 $x$ 固定，$Q=y+y'$，$|y-x|,|y'-x|\asymp R$，允许 $y=y'$。写
$$
       M_R=a_R b_R,\quad w_t=t^{3/2} b_t,\qquad
       H_s=\max_{1\le t\le s}(t/s)^\epsilon w_t .
$$
以下 $\epsilon>0$ 充分小固定。$K(z-w)=C(2z-2w)$。令 $z,w$ 独立取 $|z-x|,|w-x|\asymp s$ 的概率窗，点质量至多 $C s^{-3}$。有
$$
   \boxed{\quad
      \operatorname{av}_{z,w}
          K(z-w) C(2x+Q-2z-2w)
                 \lesssim M_R b_s^4 (H_s/w_s)^2 .
       \quad}                                                       \tag{1}
$$
这是[真二荷中介 (1)](../pole/gram.md#有限图内积)中同一壳的范数估计。不假设非零全格距磁场极限。不要求其它尺度的二荷倍增，故仍有一份过去峰值 $H_s$ 的费用。

记 $D(z,w)=C(2x+Q-2z-2w)/(M_R b_s^2)$。先给只依赖两点相对位置的粗界，再用小值集给其分壳平均的幂降。下文 $F(P,T)=C(P-T)$，两端各有两枚正标签。

## 两个标记分开的粗界

取 $\ell=1\vee|w-z|\le C s$。有
$$
                  D(z,w)\lesssim (s/\ell)^{3\rho}.                 \tag{2}
$$
这里仍用 $3-\alpha<\rho<3$ 如[联合纪录](slope.md)。$\ell$ 有界时按[真实分组](../stress/ring.md#保留真实配对)将 $Q$ 和它的两枚负伙伴抽出，费用至多 $C M_R\Theta_s$，因为 $z,w$ 在同一 $O(s)$ 团中，用[单段裂腿 (4)](../pole/split.md#二荷纪录处的一段)。余下两负伙伴与 $2x$ 的读数至多一。由 $a_s\lesssim1,\ b_s\gtrsim s^{-\rho}$ 得 (2)。

设 $\ell$ 充分大。在 $w$ 旁距离 $\lfloor \ell/M_0\rfloor$ 处沿坐标取点 $p$，$M_0$ 固定充分大。写 $D'=G_{pw}$，$B'=b_s(s/\ell)^\rho$。有 $a_s\lesssim D'\lesssim a_s(s/\ell)^\rho$，且
$$
       C(y-z+p-w)\gtrsim a_R D' ,
$$
因为反向配对 $G_{yw}G_{pz}$ 至多 $C a_R D'/M_0$。两式用[固定倍率及短偶极 (5)](../drift/visits.md#一条辅助远边和-n-1-枚短偶极)。

现在以此为辅助表，在差方向从 $y'$ 交换。
$$
\begin{array}{c|c|c}
 \text{伙伴}&\text{第一份上界}&\text{第二份上界}\\\hline
 z,w&C a_R(B')^2&C M_R(D'+\Theta_s B')\\
 p&C a_R(B')^3&C M_R\Theta_s .
\end{array}
$$
第一份只含远端 $y$，其余分别为两个双荷一枚普通腿、三个双荷一枚普通腿，正好用[单远端 (6)](../drift/visits.md#一条辅助远边和-n-1-枚短偶极)。第二份末行是 $F(Q,z+w)$。首行是 $C(Q+p-2z-w)$ 或交换 $z,w$，与 $y-z$ 或 $y-w$ 再作一次差向交换得到
$$
    G_{yz} C(Q+p-2z-w)
       \le F(Q,2z)F(y+p,z+w)+F(Q,z+w)F(y+p,2z).
$$
其中 $F(Q,2z)\lesssim M_R$，$F(y+p,z+w)\lesssim a_R D'$，而 $F(y+p,2z)\lesssim a_R B'$，末项用[近腿三点 (3)](../../non-gaussianity/twoplane/regular.md#结论)。因为 $G_{yz}\asymp a_R$，得到表中费用。合并两行除回 $a_R D'$，以 $B'/b_s=(s/\ell)^\rho,\ \Theta_s\asymp a_s/b_s$ 得 (2)。

## 用小值集保留邻近增益

取 $1\le l\le c_1 s$ 的二进半径，$k=k(l)$ 为不超过 $l$ 的最后一枚[真二荷纪录](chain.md)，$J=l/k$。设 $l\le|w-z|<2l$，记 $T=z+w$。置
$$
       \lambda=\frac{F(x+y,T)}{a_R b_s\Theta_k} .
$$
沿[真中介的同壳比较 (3)–(4)](../pole/pinned.md#同壳上界)，以下证
$$
                 D(z,w)\lesssim
                  \frac{J^2 \Theta_k}{\lambda\Theta_s}.             \tag{3}
$$
实际格上 $F(x+y,T)>0$。用差向 $y'$ 的交换，
$$
 \begin{aligned}
  &C(2x+Q-2z-2w) F(x+y,T)\\
  &\hspace{10mm}\le C(2x+y-z-2w) C(Q+x-2z-w)+(z\leftrightarrow w).
 \end{aligned}
$$
右边第二个因子按 (2) 证明中的同一比较，
$$
    G_{yz} C(Q+x-2z-w)
       \le F(Q,2z)F(x+y,T)+F(Q,T)F(x+y,2z)
       \lesssim a_R M_R b_s J\Theta_k .
$$
这里 $F(Q,T)\lesssim M_R J\Theta_k$ 用 $O(J)$ 个 $k$ 段[接链 (3)](../axis/scale.md#在一个二荷纪录处接链)，$F(x+y,T)$ 用[小值集 (2)](scarce.md#远端不同尺度)的上界。

在 $x$ 到 $z$ 的线段四分之一处取最近格点 $a$。对第一个因子用
$$
 \begin{aligned}
  G_{aw} C(2x+y-z-2w)
      \le{}& C(2x+a-z-2w) G_{yw} \\
        &+ F(2x,2w) F(y+a,T)+F(2x,T)F(y+a,2w).
 \end{aligned}
$$
末行至多 $C a_R b_s^3 J\Theta_k$。这次 $F(2x,T)\lesssim b_s^2 J\Theta_k$，仍由接链保持同点费用。首行在实现 $|z-x|$ 的坐标取中点镜面 $\vartheta$，以 $N(P)=C(P-\vartheta P)$ 表平方反射范数。由[同号反射乘积 (2)](../../embedding/association/harmonic-fold.md#结论)
$$
 \begin{aligned}
       N(2x+a)&\le N(2x)N(a)\lesssim b_s^2 a_s,\\
       N(z+2w)&\le N(T)N(2w)/N(w)
                          \lesssim b_s^4 J^2\Theta_k^2/a_s .
 \end{aligned}
$$
其中 $N(T)\lesssim b_s^2 J^2\Theta_k^2$，在 $T$ 侧用 $O(J)$ 个 $k$ 段，将各段的两端按[单段裂腿 (4)](../pole/split.md#二荷纪录处的一段)各收为同点读数，再在 $\vartheta T$ 侧重复。这两次所用普通锚点都在距离 $\asymp s$，而 $\Theta_k/\Theta_s\lesssim(k/s)^\delta$ 充分小，故常数一致。

由反射 Cauchy，首行亦至多 $C a_R b_s^3 J\Theta_k$。除以 $G_{aw}\asymp a_s$ 得第一个因子上界。代回即为 (3)。$w=z$ 时同样取 $k=l=1$，这时 $\lambda\gtrsim1$，故有 $D(z,z)\lesssim1/\Theta_s\lesssim s^{-\delta}$。

选 $0<q<\nu<1$ 足够接近一，使 $q\delta-3\rho(1-q)>\delta/2$。按[小值集 (1)](scarce.md)在 $l\le|w-z|<2l$ 的整层上
$$
          l^{-3}\sum_w\lambda^{-q}\lesssim_{q,\nu} J^{1-\nu} .
$$
以 $1-q,q$ 两个指数插值 (2)、(3)，有
$$
          l^{-3}\sum_w D(z,w)
             \lesssim (s/l)^{3\rho(1-q)}J^{2q+1-\nu}
                                        (k/s)^{q\delta}
             \lesssim J^2(l/s)^{\delta/2}.                           \tag{4}
$$
$w=z$ 可以并入 $l=1$。$l\asymp s$ 时只用 (2) 即可。

## 真中介的平方和

由 $K(z-w)\lesssim b_l^2$ 于上述 $l$ 档，且 $b_l\le B_l\lesssim(k/l)^\rho b_k$，在 (1) 中除掉 $M_R b_s^4$ 后，每档至多

$$
   C J^{5-2\rho}(l/s)^{\delta/2}\frac{w_k^2}{w_s^2}
       \le C J^{5-2\rho+2\epsilon}(l/s)^{\delta/2-2\epsilon}
                                                       \frac{H_s^2}{w_s^2}.
$$
$5-2\rho<0$。取 $\epsilon$ 充分小，对 $l$ 求和即得 (1)。这里 $l\asymp s$ 也可以直接按固定倍率可比计算。
