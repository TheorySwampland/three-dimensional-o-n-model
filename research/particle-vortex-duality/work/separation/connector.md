# 两次去掉接线端，给出单磁二点的全距离下界

**条件定理，研究推导待复核。** 三维最近邻自由 XY，临界标准柱曲率一致有界。取[小尺度一流两磁检验 (1)](lens.md#只需混合近似的一个有限精度)的全部条件，包括 $s m_{\rm ax}(b_s)\to0$、$s$ 单位的互离磁二点收敛、同一固定核和同一有限精度。这里也允许 $b_s=\beta_\chi$。写 $m=m_{\rm ax}(b_s)$，$v_s^2=X_s/s^3$，$G_b(n)$ 为轴向点积。则
$$
   \boxed{\qquad
           G_b(n)\ \ge\ c v_s^2 (1+n/s)^{-4} e^{-mn},
                                  \qquad n\ge s .
          \qquad}                                                   \tag{1}
$$
常数沿所用子列一致。更强地，单磁在零横向位移的二点与相距 $n+O(s)$ 的**两块接线方向点积**满足相同的正比例下界，见末段。

这个结论也适用于 $m$ 远小于 $1/s$ 时。在[原层原子下界](lens.md)之外还控制沿轴向的尾部，因而不必把层原子的横向质量紧性作为输入。以下在全格只用两块有限端，没有先传到零动量。

## 两块的微小移动

令 $D=Q_s$，$C=Q_s+p e_1$，$p/s=q$ 为趋于无穷的整数。各自接线成两个**不同**的自由角 $\alpha,\omega$。点积写为 $\tau=\tau(D,C)$。则
$$
      \tau\ge c q^{-4}e^{-mp},\qquad
      \limsup_s\ \max_{|w|_\infty\le Ls}
                         \frac{\tau(D+w,C)}{\tau}\le C_*          \tag{2}
$$
对每个固定 $L$ 成立，$C_*$ 不依赖 $L$。

确实，取[接线片的共同向量 (2)](../thermal/extreme.md#一枚共同的荷一向量)在全格的角预测 $U$，写 $u(p)=E[\overline{U(0)} U(p e_1)]$。它在 $p\ge10s$ 为正转移的矩，$0\le u(p)\le C$，且
$$
                            \tau\le u(p)\le C\tau .
$$
两项只差两份角平均的钉扎密度的联合均值，下界由 Ginibre，上界由[局部钉扎密度 (2)](../../../ising-to-o-n/work/xy-cft/smoothing/pin.md#局部钉扎密度)。对任意横向位移同样可比，且横移后的 $u$ 至多轴向的 $u$。于是[两份谱的端点 (4)](../thermal/extreme.md#两份谱都看得见端点)的全格证明给出 (2) 第一式。那里全格这一步只用 $sm$ 有上界。具体是从 $Q_s$ 到 $\partial Q_p$ 的点积至少为 $c q^{-2}e^{-mp}$，在外壳分成 $O(q^2)$ 个块，再用横向比较。

由 $\log u$ 凸和 $u$ 递减，对 $0\le j\le Ls$，
$$
     \frac{u(p-j)}{u(p)}
        \le \left(\frac{u(10s)}{u(p)}\right)^{j/(p-10s)}
        \le\exp\{C L (sm+q^{-1}\log q)\}\longrightarrow1 .
$$
这里的正转移可逐格读，或把 $j$ 向上取到 $s$ 的倍数。在横轴先做 Cauchy 就得 (2) 第二式。以下把两端在 $O(Ls)$ 内一起移动时也可用它。

## 只在一端的壳上工作

记 $\dagger$ 为两块各自接线后的图，$*_D,*_C$ 为只接线对应一块的图，$M_D(i)$、$M_C(i)$ 分别是只接线一块的全正磁化。先证明存在固定 $L_0$ 和 $\eta>0$，使
$$
               \max_{|i|_\infty\le L_0s} M_C(i)
                                          \ge \eta v_s \tau .       \tag{3}
$$
也就是说，至少能把 $D$ 换成一枚普通磁点。在 $D$ 外相距 $Ls$ 处取测试，仍用[小尺度检验](lens.md)中满足 $\big||x|_\infty-Ls\big|\le3s$ 的中心，每个 $L$ 固定后送 $s\to\infty$。置
$$
     \ell(F)=E_\dagger F,\qquad
              B(F)=\tau^{-1}E_\dagger[e^{\mathrm i(\alpha-\omega)}F].
$$
在以 $x$ 为中心、半径 $s/2$ 的小盒内，
$$
        |\ell(F)|\le C\mathcal N_s(F),\qquad
           |B(F)|\le C L^2\mathcal N_s(F)                           \tag{4}
$$
对每个 $L$ 在充分大 $s$ 成立，常数独立于 $L$。和[外壳上盖 (4)](lens.md#以真实命中量归一)一样，给出 $Y=\partial Q_{3Ls}$ 后，$C$ 的根角预测模至多为 $\tau(Y,C)$。覆盖 $Y$ 用 $O(L^2)$ 个 $D$ 的平移，由[接线分片](../../../ising-to-o-n/work/lee/series.md#串联与分片)和 (2) 至多付 $C L^2\tau$。测试自身先在小壳上预测，切口费用仍是常数。

若 (3) 失败，取对角列使对每个固定 $L$，该小盒上的 $M_C(i)=o(v_s\tau)$。以下写
$$
              D_i=E_\dagger e^{\mathrm i\alpha}\bar z_i,\qquad
              C_i=E_\dagger e^{\mathrm i\omega}\bar z_i.
$$
有
$$
           D_i\le C v_s L^{-d/2},\qquad
           C_i\le M_C(i)+\tau D_i,\qquad d=1+2\gamma>2 .            \tag{5}
$$
第一项将两块都钉为零角，由平行场次可加及[两段磁化 (5)](lens.md#以真实命中量归一)。第二项在 $*_C$ 上把另加的 $D$ 视为外场，用[两明腿比较 (1)](../../../ising-to-o-n/work/xy-cft/separated/outer.md#首次到达共同外点)。可先给 $D$ 另接星形边，用相对根角的插入，再送到硬极限。故在两枚互离磁点上，$P=\Phi^s_i\cdot\Phi^s_{i'}$ 有
$$
            \big|\ell(P)-E_bP\big|\le C L^{-d} .                    \tag{6}
$$
依次加两组星边，差为非负。上盖分别是 $M_C(i)M_C(i')$ 和 $D_iD_{i'}$ 乘磁单位平方。

用[共同实相位切换](jump.md#保留相同的实相位)，差源为 $\alpha-\omega$，若 $T(z)$ 是小盒的相位响应，则
$$
  \begin{aligned}
   &\left|B(P T(z))\ell(T(z))-B(T(z))\ell(P T(z))\right|\\
   &\hspace{22mm}\le
          \frac{C}{v_s^2\tau}\big(D_i C_{i'}+D_{i'} C_i\big)
                        \le C L^{-d}+o_s(1),\qquad z\in\mathbb R .   \tag{7}
  \end{aligned}
$$
(4)、(6)、(7) 正好给出[高阶实差商 (6)–(8)](lens.md#实相位下保住严格幂)的三项费用。明确地，复盘界来自 (4) 及两磁预测，至多 $C L^2 h^{-6}$。$\ell$ 在角共轭下不变，故导数仍读按 $\ell(P)$ 中心化的差。以该页的 $d',h,A$ 在三圈壳上取流点上确界，仍有
$$
           F_j\le C_A(L^2 h^A+L^{-d'} h^{-8}+L^{-d}F_{j+1}),
                   \quad j=0,1,\qquad F_2\le C L^2.
$$
这次无须取远端时间的内极限。于是 $F_0=o(L^{-2})$，违反 $Q_{Ls}$ 连同 $\alpha$ 上的单位荷 Ward 式，因 $B(1)=1$。这证明 (3)。

## 再去掉另一端

选出 (3) 的 $i$，写 $M=M_C(i)>0$。现在以 $C$ 为中心做同一论证，改在 $*_C$ 图上用
$$
            \ell(F)=E_{*_C} F,\qquad
            B(F)= M^{-1} E_{*_C}[e^{\mathrm i\omega}\bar z_i F] .
$$
原点块 $D$ 此时已经去掉。只需验证以下三项。

* (4) 仍成立，常数可依赖 $L_0,\eta$。令 $Y=p e_1+\partial Q_{3Ls}$。给出 $Y$ 后，远处 $i$ 的预测模至多为 $M_Y(i)$。在 $i$ 周围先把 $\partial Q_s(i)$ 接成自由角，Ginibre 只会放大二点。内外由该角串联，内端全正一臂至多 $C v_s$。外侧点积可将小壳扩大到 $Q_s(i)$。按 (2) 与分片，
  $$
        M_Y(i)\le C v_s\,\tau(Q_s(i),Y)
                       \le C L^2 v_s\tau\le C_\eta L^2 M .
  $$
  故仍可在测试盒先预测，再按原分盒上盖。
* 对距 $C$ 为 $Ls+O(s)$ 的小盒中磁点 $k,k'$，(6) 只用 $M_C(k)M_C(k')/v_s^2\le C L^{-d}$。
* 若对每个固定 $L$，上述小盒中均有 $G_b(k-i)=o(v_s M)$，则
  $$
             G_{*_C}(k,i)\le G_b(k-i)+M_C(k)M
                        \le o(v_s M)+C v_s M L^{-d/2}.
  $$
  在 (7) 用 $M_C(k)$ 和 $G_{*_C}(k',i)$ 作两个因子，分母换成 $v_s^2 M$，仍得同一实段上盖。

相同 Ward 矛盾排除最后一项的假设。由对角选择，得某个固定 $L_1$、某个 $\eta'>0$ 和一枚 $|k-p e_1|_\infty\le L_1s$ 的点，使
$$
                G_b(k-i)\ge\eta' v_s M
                                    \ge\eta\eta' v_s^2\tau .         \tag{8}
$$
常数可以在所用的 $s,q$ 列一致取。若要对一切充分大的 $s,q$ 同时取，只须从失败列中依次令检验半径增加、检验下界递减且 $s,q\to\infty$，同样违反上述两次论证。

## 回到原轴

由时间反射和横移 Cauchy，$G_b(k-i)\le G_b(|k_1-i_1|)$，后者沿轴递减。故对每个 $n/s$ 充分大，取 $p=(\lceil n/s\rceil+L_0+L_1+2)s$，由 (8) 得
$$
                 G_b(n)\ge c v_s^2\tau(Q_s,Q_s+p e_1).
$$
把 $L_0,L_1$ 向上取整即可。由 (2) 及 $ms\to0$ 得 (1)。$n/s$ 留在固定紧段时只用互离磁二点极限及轴向单调性。
