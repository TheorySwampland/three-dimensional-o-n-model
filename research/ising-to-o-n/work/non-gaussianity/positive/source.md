# 多枚同向远腿在磁位势公式中的直连项

**研究推导，待复核。** 用[同号远腿](scale.md)的三维最近邻球面、周期端点 $\beta_*$、固定有限 $N\ge3$、W、内尺度 $r$ 和外尺度 $s\gg r$。$c_r,c_s$ 趋于同一正数，不限制 $s g_s/(r g_r)$。普通实色含 $\sqrt2$，远窗 $W$ 按该页规范。先取偶周期热力学极限。写
$$
    \Phi_i=\sqrt{2/g_r}\,s_i,\quad \mathbf B=\sqrt2\sum_i W_i s_i,
    \quad M(H)=r^{-3}\sum_i H(i/r)\cdot\Phi_i,\quad
     m_H=G*H,\quad h_H=\int H,\qquad G(x)=1/|x|.
$$
用 $\langle\cdot\rangle_H$ 表加 $M(H)$ 后按本场配分归一的矩。各内积作复双线性延拓。固定光滑紧支向量磁窗 $H$，互离位置 $i_j/r\to x_j$，及复零向量 $\omega,v_j$，置
$$
                    A=\prod_j(v_j\cdot\Phi_{i_j})^{k_j}.
$$

## 结论

固定非负整数 $l$。取任一有限表的共同聚点，在任一实色超平面的复化内给 $H$，有
$$
      \boxed{\quad
        \langle A(\omega\cdot\mathbf B-\omega\cdot h_H)^l\rangle_H
        \ \longrightarrow\
           \sum_{0\le d_j\le k_j}
               c_{\mathbf d}(\omega;\mathbf v)
                       \prod_j\big(v_j\cdot m_H(x_j)\big)^{d_j} .
            \quad}                                                 \tag{1}
$$
这里同一式的系数不依赖所选超平面，允许任意一根复向量颜色的磁窗。换言之，在弱腿的指数生成式中可以提出 $\exp(u\omega\cdot h_H)$，剩下的每个固定系数只通过各内位置的这几份局部位势读磁窗。$l\ge2$ 时没有识别所有系数。

特别取两个位置 $x,y$，次数 $k,h$，方向 $v,w$，置
$$
    u=v\cdot m_H(x),\qquad q=w\cdot m_H(y),\qquad \ell=\omega\cdot h_H .
$$
若
$$
              P(u,q)=\sum_j c_j(x,y;k,h)
                            (v\cdot w)^j u^{k-j} q^{h-j}
$$
为普通[两处位势式](../paint/shift.md#局部次数与两个位置)，则
$$
 \boxed{\quad
       \tfrac12\langle A(\omega\cdot\mathbf B)^2\rangle_H
           \ \longrightarrow\
       \tfrac12\ell^2 P(u,q)
          +\ell\big((\omega\cdot v)\partial_u
                         +(\omega\cdot w)\partial_q\big)P(u,q)
          +R(u,q).
       \quad}                                                     \tag{2}
$$
这是 (1) 的二次展开及[一根远腿的导数](../reconnect/pair.md#结论)。只有 $R$ 未定。下文允许在 $\omega$ 固定时改变 $H$ 来取 $\ell$ 的线性项。

## 对远腿作纯虚平移

先固定实单位 $e$，所有零方向取 $e+\mathrm i b$，$b$ 是 $e^\perp$ 内的实单位向量。$H$ 暂在 $e^\perp$ 内取实值。对正实系数 $\lambda,\lambda_j$ 置
$$
         J=\lambda\,\omega\cdot\mathbf B+
                       \sum_j\lambda_j v_j\cdot\Phi_{i_j}.
$$
由[首二阶的整函数估计 (3)](../paint/shift.md#只用前两个导数控制全部高阶导数)，
$$
 \begin{split}
   \left|\left\langle
          \exp\{z(J-\lambda\,\omega\cdot h_H)\}
     \right\rangle_H\right|
       &\le\exp\!\left\{\Re(z A_1)+
                 \frac{|z|^2}2\big(|A_1|^2+\Re A_2\big)\right\},\\
            A_i&=\langle(J-\lambda\,\omega\cdot h_H)^i\rangle_H .
 \end{split}                                                       \tag{3}
$$
确实 $\lambda\omega\cdot h_H$ 是纯虚数。将原变量减去这一常数时，右边二次项中的 $|A_1|^2+\Re A_2$ 不变。对实横场每个固定值先取格距极限。弱腿本身的一、二阶极限分别是 $\omega\cdot h_H,(\omega\cdot h_H)^2$，由[两根同号腿的磁源式 (5)](../arrival/square.md#两枚同号腿的磁源次数)及[光滑端的全配对 (1)](scale.md#结论)。单弱与单内点的混合项由[单腿公式 (3)](../reconnect/response.md#一枚远腿和一枚内点的所有实配对)给出。故平移后弱腿的全部首二阶只给混合常数 $\omega\cdot v_j$。内点的首二阶由[内点公式 (5)](../paint/shift.md#消去一个实磁方向)给出。

在零场用未平移的 $J$。与任一普通磁窗的两点费用有界，$J$ 的二点亦有界，因弱腿自接为零，内点各自的自接为零。于是[共同轴的次数](../reconnect/degree.md#共同轴的次数)和[多根同向负荷的同一估计](../arrival/square.md#两枚同号腿的磁源次数)可用。具体地，所有固定腿间的内积非负，普通磁窗沿纵轴用绝对值大窗，给出全纯紧集的一致界。沿纵轴为正且横向虚部受纵轴支配的磁射线，用[有限磁阶](../insert/phase.md#同一纵轴和多种横向零向量)，总次数至多 $l+\sum_j k_j$。在源族中补入一个纵向大窗再按多项式唯一性，去掉高斯指数后得到全部磁源系数的同一总次数界。对普通固定点、弱腿各自按共同轴的零方向幂取有限基，得在全部零方向的共同子列上有相同的界。

在 $H$ 上加实横色磁窗 $t a f$，其中 $a\in e^\perp$ 是实单位向量，且 $(v_j\cdot a)(G*f)(x_j)=0$ 对所有 $j$ 成立。按 (3) 右边各项的已知极限，对任一固定阶，先取格距极限所得系数对 $t\in\mathbb R$ 有统一界。对 $\lambda,\lambda_j$ 取有限个正实值插值，得 (1) 左侧的极限亦然。它是 $t$ 的多项式，故保持常数。

最后逐槽使用[超平面内的分离](../reconnect/response.md#在超平面内分离各槽)。确实先使全部点位势为零，按各槽的共同轴谐波基，包括 $\omega$ 的第 $l$ 次谐波，消去磁窗的其余资料。再令仅一处位势非零，在 $a^\perp$ 内对该处零方向作张成，其余方向不受限制，得到每处只读一个标量。操作是多项式恒等式，按实旋转的复延拓和连续性保留所有零方向。相交超平面上一根共同的实向量可用作插值方向，对与它内积非零的 $v_j$ 得到相同系数。最后按全纯性延拓并用齐次次数去掉 $d_j>k_j$ 的项。此处不需要弱腿自身的标量位势作插值，因为它的直接项已经平移消去。
