# 任意分量、弱外端及两个不同探针

**研究推导，待复核。** 取任意有限零场铁磁球面图，整数 $N\ge2$。取单实轴规范 $V(a,b)=\langle X_aX_b\rangle$，$V=V(f,f)$，$d=V^2-\langle X_f^4\rangle/3$。$w,f$ 非负，$W=V(w,f)>0$ 任意小。若 $|g|,|h|\le f$，则有绝对常数使
$$
 \boxed{\quad
    |\langle X_w X_f Y_gY_h\rangle-W V(g,h)|
        \le C W\sqrt d.
 \quad}                                                            \tag{1}
$$
$X,Y$ 为两条正交实轴。左侧是[无场桥](../amplitude/transverse.md#精确的后验与两条解析界)读完后 $V_{q_*}(g,h)$ 平均与初值之差乘 $W$。对任意非负分拆 $f=\sum_i f_i$，还可把左边换成沿 $g=f_i,h=f_j$ 的所有有序对逐项取绝对值之后的和，此时右边改为 $CW\sqrt V\,d^{1/4}$。(2) 同样允许按这个较弱版本求和。同窗四点一项小就够，不另要弱外腿和其它窗联合 Wick，也不需要异轴负关联。因此在任意前缀 $\tau$，有
$$
  |V_{q_\tau}(g,h)-\mathbb E_0[V_{q_*}(g,h)\mid\mathcal H_\tau]|
                    \le C\sqrt{d_{q_\tau}}.
                                                                    \tag{2}
$$
对两块各至多二维的模型，可用[振幅倾斜 (3)](../amplitude/tilt.md#另一块的整张条件矩表)在分拆求和后仍取 $C\sqrt d$ 形式。

## 同号两腿的双线性型

令 $z=X+\mathrm i Y$，$G_{ab}=\langle z_a\bar z_b\rangle=2 V(a,b)$，定义
$$
    R_{ab;kl}=G_{ak}G_{bl}+G_{al}G_{bk}
                                 -\langle z_a z_b\bar z_k\bar z_l\rangle .
$$
两对可以整体交换。对 $v\ge0$，$R_{ab;vv}$ 作为 $a,b$ 的矩阵同时逐项非负和半正定。取
$\log\langle\exp(z_p+\bar z_v)\rangle$ 在 $p=0$ 的负 Hessian，它正好是这张表的一半。逐项符号见[一侧荷源 (2)](field.md#一侧荷源)，半正定用[单侧对数凹性](../../phase-diagram/charge.md)或[一访矩阵的证明](../traceaxis/active.md#一访的矩阵)。下文令 $0\le g,h\le f$，一般情形拆正负。由总荷平衡和[一根外腿](../amplitude/tilt.md#一根外腿的高阶相对估计)，
$$
      R_{ff;ff}=8d,\qquad 0\le R_{wf;ff}\le8W\sqrt d .
$$

首先 $|R_{wf;gg}|^2\le R_{ww;gg}R_{ff;gg}$，第一因子至多 $2G_{wg}^2$，后者是 $R_{gg;ff}\le8d$。这里使用的四荷矩非负由角 Fourier 展开给出。对 $(g+h)/2,g,h$ 极化可得
$$
                  |R_{wf;gh}|\le C W\sqrt d .                      \tag{3}
$$
对另两种位置，任取 $0\le v\le f$，有
$$
    |R_{wg;vv}|^2\le R_{ww;vv}R_{gg;vv}
       \le 2G_{wv}^2 R_{ff;vv}\le 16 G_{wv}^2 d .
$$
第二步用了 $R_{\cdot,\cdot;vv}$ 逐项非负，可把 $g$ 两次换成 $f$，再交换两对，将 $v$ 两次换为 $f$。由此对 $(f+h)/2,f,h$ 极化即得
$$
      |R_{wg;fh}|+|R_{wh;fg}|\le C W\sqrt d .                         \tag{4}
$$
最后令 $D_{ab|kl}=V(a,b)V(k,l)-\langle X_aX_bY_kY_l\rangle$。共同转角给
$R_{ab;kl}=4(D_{ak|bl}+D_{al|bk})$，故
$$
             8 D_{wf|gh}=R_{wg;fh}+R_{wh;fg}-R_{wf;gh}.
$$
代入 (3)–(4) 即得结论。

## 在分拆前取绝对值

先看 (4)。令 $g=f_i$，每个 $i$ 分别挑选子窗 $0\le h_i\le f$。在 $R_{w f_i;v v}\ge0$ 中取 $v=f\pm r h_i$，$0<r\le1$，再对 $R_{w f_i;h_i h_i}$ 直接舍去四荷矩，得
$$
   2\sum_i |R_{w f_i;f h_i}|
       \le R_{wf;ff}/r+2r\sum_i G_{w h_i}G_{f_i h_i}
       \le 8W\sqrt d/r+8rWV .
$$
取 $r=d^{1/4}/\sqrt V$，零值取极限。对每一行分别把其中非负、非正的列相加作 $h_i$，就控制了这一组分拆矩阵的绝对值和。另一组换行列即可。

剩下的 (3) 项，不假设 $R_{wf;gh}$ 对 $g,h$ 半正定。然而它在相同非负窗上非负，故
$$
    R_{wf;f_i h_i}\ge
          -\sqrt{R_{wf;f_i f_i} R_{wf;h_i h_i}}
          \ge -C\sqrt{G_{w f_i}G_{f f_i} W\sqrt d}.
$$
第一步只要展开 $R_{wf;v v}$，令 $v$ 取 $f_i,h_i$ 的非负组合。第二步用四荷矩非负和 (3)。在每一行取负项所对应的列之和为 $h_i$，再用 $\sum_i\sqrt{G_{w f_i}G_{f f_i}}\le2\sqrt{WV}$。因此负部求和至多 $CW\sqrt V\,d^{1/4}$，有号总和为 $R_{wf;ff}$，故这一组也成立。以上估计在当前余图上照用，(2) 可在读到历史后再决定分拆。

对 (1)，同一推理还允许把外端以任意有限方式拆成 $w=\sum_j w_j$，先对每个外端和每一项取绝对值，再求和。各个右侧只通过 $V(w_j,f)$ 线性依赖 $w_j$。


## 受控子窗

(4) 前的放大还给出任意 $0\le g\le f$ 的同窗亏损不超过 $d$，无需假设增边符号。事实上
$$
            R_{gg;gg}\le R_{ff;gg}=R_{gg;ff}\le R_{ff;ff}.
$$
更一般地可在 $0\le g,h\le f$ 时先估 $R_{gg;hh}\le8d$，再对两对分别极化，故四根均受控的任意实测试的 $R$ 均为 $O(d)$。
