# 真实一步的势及概率同时满足有限阶公式

**研究推导，待复核。** 取[高矩小势](local.md)的 $V_j\equiv H_j$，令 $\mathcal T$、$\mathscr L$ 为[同一份形式后验](prefix.md)，在 $q$ 的实部写 $\mathcal P,\mathcal L$。同一符号也可用在只取有限阶的齐次和上。固定任意 $A>0$，取 $n$ 使 $(n+1)\lambda_0>A$，只用预定的有限多个半范数，按需要增长窗口。则
$$
    \boxed{\qquad H_{j+1}\equiv
                [\mathcal T(H_j)]_{\le n}+O_{\mathcal S}(d^A).
             \qquad}                                                \tag{1}
$$
这直接由[补读差 (3)](local.md#补读差给出的准确更新)、[条件对数展开 (1)](posterior.md#实际前缀按任意固定阶展开)第一行及[形式平移差 (3)](prefix.md#逐项得到形式更新)相加得到。$\mathcal B$ 把细表的平移差送成联合表中粗位的平移差。最后才给粗表作 $\mathcal R_q$，所以所列的同余在**单一粗表**上成立。各次选择固定群平均不改变 $\mathcal T$，因整块求和和真实预测都等变。

## 对任意测试作真实读取

为同时处理反向泛函，对 $q$ 下的 $X\in\mathcal S_\infty$ 取
$$
  \widehat p_j(X)=q(X)+\sum_{l\ge0}q\left[
       \mathbf1_{G_l}\left(\frac{p_{j,B_l}}{q_{B_l}}-1\right)
                              (\Pi_l^q-\Pi_{l-1}^q)X\right].
                                                                    \tag{2}
$$
$G_l$ 是[原比例好集](../equator/overlap.md#将一份实际变量读在另一份律上)，$1/2\le p_{j,B_l}/q_{B_l}\le2$。

这是真正的线性泛函，$\widehat p_j(1)=1$，任意 $u>1$ 有 $|\widehat p_j(X)|\le2 |X|_{u,0}$。不要求它在所有 $q$ 等价类上等于 $p_j$ 的积分。对半宽 $r$ 的有界柱 $X$ 有
$$
      |\widehat p_j(X)-p_j(X)|
                \le C_A d^A(1+r)^{C_A}\|X\|_\infty.               \tag{3}
$$
当 $r\le d^{-\tau}$ 时在各投影层上用[增长表 (2)](../precision/ratio.md#增长盒上除任意小质量外的双向相对误差)即可，因为撤去 $G_l$ 后有限和准确等于 $p_j X$。更大 $r$ 用多项式上盖。对 $p_j$ 一侧有有界柱逼近、模共同有界、$L^u(p_j)$ 逼近尾为 $C(1+l)^C e^{-c(l-C r)}$ 的读数 $Z$，有同样的
$$
          |\widehat p_j(Z^\sharp)-p_j Z|
                    \le C_A d^A (1+r)^{C_A}\sup_l\|Z^{[l]}\|_\infty.
                                                                    \tag{4}
$$
这里 $Z^\sharp$ 用相邻柱逼近增量。先截到 $C'(r+\mathscr L^2)$，真实尾可直接付，换律尾由相应 $G_l$ 支配到 $q$ 后逐层求和。低层用 (3) 并去掉各自好事件。可先把 $\sup_l\|Z^{[l]}\|_\infty$ 归一成一，在该归一上要求所写的指数逼近。

## 反向一步

对 $X\in\mathcal S_\infty$ 有某组固定 $u,m$ 使
$$
 \boxed{\quad
  \left|\widehat p_j(X)-
         \widehat p_{j+1}\left([\mathscr L(H_j)X]_{\le n}\right)\right|
                                      \le C d^A |X|_{u,m}.
     \quad}                                                          \tag{5}
$$
写 $n$ 时只计 $H_j$ 的次数，不计 $X$。先对半宽 $r$、模至多一的柱。$p_j X=p_{j+1}\mathcal R_p X$。上述 (3)、(4) 和[可变半宽 (4)](posterior.md#可变半宽)给 $C d^A(1+r)^C$ 上盖。所用 $\mathcal R_p X$ 的柱逼近即在有限粗盒内预测，由[完整报告环](../relative/matched.md#结果)有 (4) 需要的均值指数尾。

为从有界柱转为 (5)，先取 $A<A'<(n+1)\lambda_0$。上述估计可用 $A'$。另一方面不带 $d$ 的小量时，(5) 左边至多 $C |X|_{u_0,m_0}$，由[形式后验的逐阶连续性](prefix.md#局部后验)、(2) 和各 $H_j$ 的共同半范数上盖。对支在 $B_r$ 的柱这是 $C(1+r)^{m_0+1}\|X\|_{u_0}$。以 $u$ 足够大在 $L^{u_0}$ 和 $L^\infty$ 两式之间插值，使 $A'(1-u_0/u)>A$，也可用对偶密度的 Hölder。按层求和，得 (5)。若为正次数的任一预定有限组算子选择足够高的输入矩，所需损失仍是固定的。
