# 一处高阶相遇足以把漂移误差降到相对小量

**条件推导，待复核。** 保留[短路的两份解析参照](residue.md)。考虑实际的修正磁表和磁柱坐标
$$
    p_s=P(\mathbf Y_s(0)-\mathbf Z_0),\qquad \xi_s=\phi^{-1}(p_s).
$$
按[原定义](../analytic/coordinate.md#以实际位置为原点)，$Y_s(v)$ 是以 $p_s$ 为基点的整表，$g_s(v)$ 为同一磁柱坐标中的漂移，$g_s(0)=p_{s+\ell}-p_s$。注意 $p_s$ 已减去固定常数。令 $w=w_s$ 为实际速度及时间尾。沿磁律趋于 $Q$ 的列有 $p_s,\xi_s\to0$。

## 相遇条件

令 $x=\xi_s$。在[主化后的短路](resolve.md#在一份图内先到零层)选取 $\gamma$，起点 $z$，终点 $x$，令 $v_0=\phi(z)-p_s$。对某个 $k\ge2$ 满足 $\delta(k+1)>1$，假设实际展开在这个驻定点满足
$$
 \begin{split}
   \|Y_s^{[k]}(v_0)-\mathbf Z(z)\|_{\eta_0}
             +|g_s^{[k]}(v_0)|
     &\le C\big(|v_0|^{k+1}+w^2\big).
 \end{split}                                                        \tag{1}
$$
$\eta_0$ 预留后续两次表权间距。方括号为原点至 $k$ 次的 Taylor 多项式。则
$$
 \boxed{\quad
    \xi_{s+\ell}-\xi_s=f(\xi_s)+o(1)|f(\xi_s)|+O(w_s^2) .
     \quad}                                                         \tag{2}
$$
这里只需一处相遇。没有把驻定端设为原格的极限点。

## 沿同一控制比较

取 $d=|h(x)|$，$L=\ell(\gamma)$，$v(t)=\phi(\gamma(t))-p_s$，其长度和模均至多 $CL$。简写
$$
       Y(t)=Y_s^{[k]}(v(t)),\quad g(t)=g_s^{[k]}(v(t)),\quad
       Z(t)=\mathbf Z(\gamma(t)),\quad b(t)=J f(\gamma(t)).
$$
有 $\sup |b(t)|\le C d$，因 $|f|\asymp |h|$，且路上 $|h|\le C d$。记 $D=\sup_t|g(t)-b(t)|$。由[有界系数控制式 (3)](../analytic/control.md#从实际基点开始的解析积分)，
$$
     \int\|dY-\mathfrak W(Y)\,dv\|_{\eta_1}
       +\int |dg-\mathfrak D(Y)\,dv|
             \le C L (D+d+L^k+w^2)
                                                                    \tag{3}
$$
其中 $\eta_0<\eta_1<\eta_2$，表权间距先固定。对 $Z,b$ 的这两项，[解析参照的缺陷 (2)](residue.md#两份解析参照)分别至多 $C d$ 和 $o(d)$。

先只减第一式。对表差用[一次损失的积分](../analytic/control.md#从实际基点开始的解析积分)，按同一控制的变差反复代入，得
$$
      \sup_t\|Y(t)-Z(t)\|_{\eta_2}
                   \le C\big(d+L D+L^{k+1}+w^2\big).
                                                                    \tag{4}
$$
具体地，初值误差由 (1) 给出，(3) 及其解析对应项都是 $\eta_1$ 中有限变差的源。在线性化的迭代中，第 $n$ 项的有序积分至多乘 $(C n L/(\eta_2-\eta_1))^n/n!$，故小长度时只有固定倍损失。

再减第二式。$\mathfrak D$ 在所用固定表权中有界 Lipschitz，由 (4)
$$
          D\le o(d)+C(w^2+L^{k+1})+C L(d+D).
$$
吸收最后的 $CLD$，又 $L^{k+1}\le C d^{\delta(k+1)}=o(d)$。在 $t=1$ 便得
$$
       g_s(0)=J f(\xi_s)+o(d)+O(w^2).
$$
$d=0$ 时取常路，(1) 已给此式。最后 $\phi^{-1}$ 的导数在 $p_s$ 趋于 $J^{-1}$，$g_s(0)=O(w)$。对这一步作 Taylor 展开即为 (2)。

上述估计先在任何趋向 $Q$ 的实际列上使用。写成带固定 $\varepsilon$ 的不等式时，若对某 $\varepsilon>0$ 在任意小邻域和任意晚期都不能取共同的 $C_\varepsilon$ 使
$$
  |\xi_{s+\ell}-\xi_s-f(\xi_s)|
            \le\varepsilon |f(\xi_s)|+C_\varepsilon w_s^2 ,
$$
就可取趋于 $Q$ 且使所需常数发散的反例列，违反 (2)。故可以在一份实际访问中逐步使用。
