# 转动两组场时分别保留一个指定外端

**研究推导，待复核。** 取有限零场铁磁球面图，固定整数 $N\ge3$，$f,g,w$ 为任意非负磁窗，可相交。取正交单位轴 $X,Y,Z$，同样的字母表示自旋分量。各点的实际半径可吸收到边强和窗里。给定 $-1\le t\le1$，在场
$$
                  H_t=fX+g(tX+\sqrt{1-t^2}\,Y)
$$
下记 $K^{(t)}(v,w)=\langle Z_v Z_w\rangle_{H_t}$。只用一轴的实场 $hX$ 下记 $K_h$。允许任意改动一侧，不要求反射对称性。

## 两枚 Stieltjes 函数

对每个 $w$，**分别**有
$$
 \boxed{\quad
      A(t)=K^{(t)}(w,f),\qquad B(t)=K^{(t)}(w,g)
        \quad\text{均为}\quad
        d+\int_{[1,\infty)}\frac{d\mu(r)}{t+r}
      \quad(-1<t\le1),
       \quad}                                                       \tag{1}
$$
其中 $d\ge0,\ \mu\ge0$，$\int r^{-1}d\mu<\infty$。两式在 $t=-1$ 取连续极限。因此
$$
 \boxed{\begin{aligned}
       K_{f+g}(w,g)&\le K^{(0)}(w,g)\le K_f(w,g),\\
       K_{f+g}(w,g)&\le K_{f-g}(w,g),\\
       K_{f+g}(f,g)&\le K_f(f,g)\le K_0(f,g).
 \end{aligned}}                                                     \tag{2}
$$
第一行的末步用[同一横向探针 (3)](../../continuity/probe-field.md#二同时加探针)，第三行末步取零背景。第一行给任意同向背景下**向新加场本身**的横核比较。特别令 $g$ 支于一点，便有一端位于加场点的比较。不要求两块振幅有格条件。

### 分开两个留数

沿用[相对转角的代换](../replica/through.md#零方向同时看到两边的平均)，取
$$
 a=\lambda X+\xi Y,\quad b=\lambda X-\xi Y,\qquad
        \xi^2=1-\lambda^2,\quad t=2\lambda^2-1 .
$$
此时 $a^2=b^2=1,\ a\cdot b=t$。在 $\Re\lambda>0$ 有 $|\Im\xi|<\Re\lambda$，由 $|1-\lambda^2|<1+|\lambda|^2$ 得到。先取 $f_i+g_i>0$。对[球面稳定逼近](../../continuity/cone-source.md#实铁磁图)中的多项式配分 $P$ 使用场 $a f+b g$。按各向同性的配对收缩，$P$ 是 $t$ 的实多项式，在 $\Re\lambda>0$ 无零点，故根均 $\le-1$。近于真实配分的逼近还可取 $P(-1)>0$。

将 $P$ 在 $w$ 上的向量对数导数写成
$$
                       a A(t)+b B(t).
$$
确切地，按留下的场腿是 $a f$ 还是 $b g$ 分开计数。两份有理函数恰为 $Z_w Z_f$ 或 $Z_w Z_g$ 两枚垂直腿的二阶配分导数除以 $P$。这是因为二阶改用垂直腿时，两腿只能相接，换回第一根探针原先的接法即是所写两项。下文先用 $A,B$ 记这两份有理函数。

在 $w$ 上沿 $X\pm\mathrm i Y$ 加独立右半平面源，仍满足开锥管。由源多项式所有根实部非正，或该多项式为常数，得到
$$
          \Re\big(\lambda(A+B)\pm\mathrm i\xi(A-B)\big)\ge0
                              \qquad(\Re\lambda>0).                 \tag{3}
$$
在 $t=-r<-1$ 对应的 $\lambda=\mathrm i\tau$，$\tau=\sqrt{(r-1)/2}>0$，可在邻域取解析支 $\xi(\mathrm i\tau)=\sqrt{1+\tau^2}$。两项的极点都只能为单极点，留数非负实，因可从右半面任意斜率趋近。故 $A,B$ 在 $t=-r$ 至多各有单极点。以 $\alpha,\beta$ 记它们关于 $t$ 的留数，(3) 的两份留数为
$$
              \frac{\tau(\alpha+\beta)
                      \pm\sqrt{1+\tau^2}(\alpha-\beta)}{4\tau}\ge0 .
$$
特别 $\alpha,\beta$ 分别非负。无穷远时取 $\mathrm i\xi/\lambda\to1$ 的支，右半平面上的同一极角论证限制 (3) 的每个表达式至多线性增长，所以 $A,B$ 在无穷远都有有限极限。沿正实 $\lambda$ 趋于无穷，将 (3) 除以 $\lambda$，知两个极限分别非负。部分分式即证多项式阶段的 (1)。

最后取逼近极限，再去掉 $f_i+g_i>0$ 的限制。系数所给的质量在 $t=0$ 都有统一上界，故可将 $d$ 与 $r^{-1}d\mu$ 同时视为 $[0,1]$ 上的测度，前者放在零点，后者推到 $1/r$。任取弱极限，用核 $1/(1+t/r)$ 即得 (1)。真积分的连续性给出 $t=-1$ 处的结论。

## 任意正场的割

对任意同向背景 $h\ge0$，令 $\mathcal T_{ij}=h_i h_j K_h(i,j)$，$\mathcal G_{ij}=h_i h_j K_0(i,j)$。于是对任意表 $0\le c_i\le1$，
$$
           \sum_{i,j}c_i(1-c_j)\mathcal T_{ij}
                 \le\sum_{i,j}c_i(1-c_j)\mathcal G_{ij}.           \tag{4}
$$
取 $f=ch,\ g=(1-c)h$ 即可。对实表 $u$ 取 $c_i=\mathbf1_{\{u_i>v\}}$，再积分 $v$，得到
$$
           \sum_{i,j}|u_i-u_j|\mathcal T_{ij}
                 \le\sum_{i,j}|u_i-u_j|\mathcal G_{ij}.
$$
对负侧已改动的真实余图也可逐图使用。(4) 控制两组的交叉总量，尚不保证单独指定的 $i,j$ 这一项也受控，故还不能直接替换[立方体传递](cube.md#固定边界的横向核)中的逐点单调性。
