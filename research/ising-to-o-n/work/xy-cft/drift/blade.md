# 一条普通桥的随机切口两侧在远处互离

**研究推导，待复核。** 取[独立桥平移](near.md)的三维 $\beta_\chi$ 临界自由 XY、$f,G,K,Q_R,X_R,a_R$，假定 $Y_R=\sum_{Q_R}K=R^{o(1)}$。在普通桥 $\mu_{ff}$ 上写有序步列 $(x_i)_{0\le i<n}$，$n$ 计含首末的到达次数。固定任意常数 $L\ge4$，只计留在 $Q_{LR}$ 里的步列。令
$$
  D_s(h)=
  \#\{ k:\ \exists i<k<j,\quad |x_i-x_j|_\infty\le h,\quad
                                  |x_i-x_k|_\infty\ge s\} .
$$
有某个 $\alpha>0$，使 $1\le h\le s/2,\ 2\le s\le R$ 时
$$
 \boxed{\quad
     \int\mathbf1_{\{x_\bullet\subset Q_{LR}\}}D_s(h)\,d\mu_{ff}
                          \lesssim_L (1+h)^{11}s^{-\alpha}R^3 B_R,
         \qquad B_R=\max_{l\le R}(l/R)^{7/4}\sqrt{K(l e_1)} .
         \quad}                                                     \tag{1}
$$
这里重要的是 $Q_s$ 的位置以**切口**为中心可以在读路以后选定。由于 $R^3 B_R\le R^{3/2+o(1)}$，在一条长度至少 $R^{3/2-o(1)}$ 的桥上，等概率取切口时两段在距切口 $R^\eta$ 以外没有 $R^\kappa$ 以内的接近，除一项幂小质量，$\eta>0$ 任意固定，$\kappa>0$ 充分小。此处未要求对该长度事件的概率作下界。

## 三次切口

对指定的 $x=x_i,\ z=x_k,\ y=x_j$，按所有满足 $i<k<j$ 的三步选择计重，未归一总质量至多为固定常数乘
$$
             C(2x+2y-2z-f-f) .
$$
带 $f$ 的记号表示逐端求和。事实上在 $x,z,y$ 各断开一次接合，从 $x$ 到 $z$ 的步段、从 $y$ 到末端的步段均反向，故四个输出段都从两外端或 $z$ 指向 $x,y$。标签次序给出逆变换，三处增加的配对阶乘由[固定源重数矩](../../large-charge/twotrail.md#单点次数与访问概率)吸收，如[两处切口](near.md#近接的两处切口)。这一步没有拆成相互独立的前后两段。

置 $w=\mathbf1_{Q_{(L+3)R}}/(R^3\sqrt{a_R})$，并按
$P_j(x;g)=\langle z_x^j\bar Z_g^j\rangle$ 的多线性形式取
$P_j(x;g_1,\ldots,g_j)$。同上文的[双份荷表乘积界](../../infrared/charged.md#证明)，用 $\mathfrak b=2x-2y$，得
$$
  C(2x+2y-2z-f-f)
     \le\frac{\sqrt{P_4(x;z,z,w,w) P_4(y;z,z,w,w)}}{K(x-y)} .
                                                                    \tag{2}
$$
这里先将 $f$ 增至 $w$。做 Cauchy 时在两个原始外端上平均。

## 固定切口的一访衰减

在 $x$ 钉点后，依次加 $z,w,z,w$ 四条腿。由[同号源 (2)](../../non-gaussianity/reconnect/pin.md#钉点后的同号源)，第三条与第四条的增量比分别不超过只保留最早一枚 $z$ 或只保留最早一枚 $w$ 后的比。因此
$$
   P_4(x;z,z,w,w)
      \le K(x-z) P_2(x;w)
                    \frac{P_2(x;z,w)}{G(x-z)P_1(x;w)} .
$$
$P_1(x;w)\gtrsim\sqrt{a_R}$，$P_2(x;w)\lesssim_L B_R$ 在 $Q_{LR}$ 内成立，见[全尺度一访 (2)–(3)](../virial/charge.md#所有尺度)。当 $s\le |x-z|_\infty$ 时，对最后比值用[两条腿的严格幂降](cone.md)，可得
$$
          P_4(x;z,z,w,w)\lesssim_L
                          K(x-z) B_R\,s^{-\alpha_0}.                \tag{3}
$$
确实把 $w$ 腿分成距 $x$ 至少 $\sqrt{s}$ 或更短两部分。长的部分直接用一访幂降，短的部分用同点次乘性，所占 $P_1(x;w)$ 的比例至多 $C X_{\lceil\sqrt{s}\rceil}/X_R\lesssim R^{-1/2}$，末步用[全尺度二点下界](../axis/strict.md)和红外。$\alpha_0>0$ 充分小亦可用于 $y$，因为 $|z-y|_\infty\ge |z-x|_\infty/2$。

按 $t\le |x-z|_\infty<2t$，$t=s,2s,\ldots$ 分层，在 (3) 用 $t\wedge R$ 替换 $s$。固定 $x,y$，由 (2) 对该层全部 $z$ 求和，Cauchy 给
$$
          \lesssim_L (1+h)^8 B_R\,t^{-\alpha_0}Y_{3t}.
$$
因为 $t\le2LR$，且 $K(x-y)^{-1}\lesssim(1+h)^8$。题设使上式中的 $t^{-\alpha_0}Y_{3t}\lesssim t^{-\alpha_0/2}$。对各层求和，再数 $O_L(R^3)$ 个 $x$ 和每个 $x$ 至多 $C(1+h)^3$ 个 $y$，得到 (1)，可取 $\alpha=\alpha_0/2$。

## 条件于独立相交的切口

在[两条独立桥](near.md)的测度 $P$ 上假设两桥都留在 $Q_{LR}$，且有共同访问。给定第一条 $A$ 的步列，另一条访问其中一点的总质量至多 $C_L n(A) B_R$，由[普通一访](../../switch/visit/ordinary.md)及 $P_2(x;f)\lesssim_L B_R$。因此对任意 $\xi>0$，
$$
      P\{A\cap B\ne\varnothing,\ A,B\subset Q_{LR},\
                       n(A)\le R^{3/2-\xi}\}
                       \le R^{-\xi+o(1)}.
$$
也可以不截长度直接把该上界乘 $D_s(h)/n(A)$。给定两条路径以后各自独立等概率选一次到达作切口。则以下三项同时发生的质量至少为 $d-O(1/L)-O_L(R^{-\kappa})$，其中 $0<\eta<1$ 可任意固定，$\kappa>0$ 充分小。

* 两路留在 $Q_{LR}$。
* 各自任一切口前后、且距该切口至少 $R^\eta$ 的两点，相距至少 $R^\kappa$。
* [全部小平移](multiplicity.md#三维中全部小平移的不同交点) $v\in Q_{R^\kappa}$ 下两路仍有至少 $\kappa\log R$ 个不同的共同点。

第二项的量词指对已取定的那个切口，在两段中各任选一个距切口至少 $R^\eta$ 的点。确实在原位移有相交的质量至少 $d$，出盒由[六面触及](image.md#不损失的方向)和滑动红外支付 $O(1/L)$。第二项在相交且留盒上失败的费用至多
$$
      C_L B_R \int\mathbf1_{\{x_\bullet\subset Q_{LR}\}}
                   D_{\lfloor R^\eta\rfloor}(\lceil R^\kappa\rceil)\,d\mu_{ff}
          \le R^{11\kappa-\alpha\eta+o(1)}
$$
及另一条的同式。最后一项在相交上失效的费用仍由 (5) 型平移并界支付。
