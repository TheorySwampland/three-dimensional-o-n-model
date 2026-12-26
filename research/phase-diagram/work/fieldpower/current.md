# 固定一个终点时的逐边净流上界

研究推导，待复核。取任意整数 $d\ge3$，任意有限连通图上的零场铁磁 $O(d)$ 单位球面模型，边强允许非齐次，连通指正强度边连通。可以有平行边。令 $X,Y,Z$ 为三根正交轴，
$$
       G_{iy}=\langle s_i\cdot s_y\rangle,\qquad
       W_{iy}=X_i Y_y-Y_i X_y .
$$
对任意不同点 $i,y$，在任一指定有向普通边 $a\to b$ 上置
$$
      j_{iy}(a,b)=\frac{d J_{ab}}{2G_{iy}}
                                  \langle W_{iy}W_{ab}\rangle .
$$
$J_{ab}$ 只取该边的强度。允许 $i$ 或 $y$ 落在边上，共用端点无需任何修正。令 $j_{yy}=0$。共同终点可以是一组钉在同一方向的点，把这组点合并成自由的 $y$ 再作共同旋转即可。特别给原图任意非负同向场时，只须把各场作为至 $y$ 的边加入。

## 结论

$j_{iy}$ 是从 $i$ 到 $y$ 的单位流，允许正负。写
$$
    p_y(a,b)=j_{ay}(a,b),\qquad
         K^a_{iy}=\langle Y_i Y_y\mid s_a=e_X\rangle .
$$
$p_y(y,b)=0$，各 $a\ne y$ 的 $p_y(a,b)$ 非负且对所有出边之和为一。对所有 $i\ne y$、$a\ne y$ 有
$$
    \boxed{\quad
       j_{iy}(a,b)
           \le p_y(a,b)\left[1-(d-2)\frac{K^a_{iy}}{G_{iy}}\right]
           \le p_y(a,b)\left[\frac2d+
              \left(1-\frac2d\right)\frac{G_{ia}G_{ay}}{G_{iy}}\right]
           \le p_y(a,b).
             \quad}                                                   \tag{1}
$$
若 $a=y$，则 $j_{iy}(y,b)\le0$。从而对每条指定有向边，允许把起点放在 $y$ 时，
$$
           -p_y(b,a)\le j_{iy}(a,b)\le p_y(a,b).
$$
两个端值分别由 $i=b,a$ 取得。系数 $d-2$ 的余项在删去 $a$ 后 $i,y$ 仍连通时严格为正。对任何非空 $S$ 不含 $y$ 以及任意 $i\in S$，在 $S$ 到补集的全部有向边上有
$$
    \boxed{\quad
      \sum_{a\in S,\ b\notin S}p_y(a,b)
         \ge 1+\frac{d-2}{G_{iy}}
                 \sum_{a\in S,\ b\notin S}p_y(a,b)K^a_{iy}.
             \quad}                                                   \tag{2}
$$
这里是逐边、逐割的结论，未要求任何真实磁化随加键单调。

## 单位流和钉住的第一端

在 $a$ 处用 $XY$ 转动，令 $X'=-Y,\ Y'=X$。指数的导数为 $\sum_b J_{ab}W_{ab}$，而 $W_{iy}$ 的导数为 $(\mathbf1_{a=y}-\mathbf1_{a=i})(X_i X_y+Y_iY_y)$。分部并用旋转对称性，就有 $\sum_b j_{iy}(a,b)=\mathbf1_{a=i}-\mathbf1_{a=y}$。也可以将 $X+\mathrm iY$ 及其共轭在 $i,y$ 插入，再用有向角边展开，$j$ 是该源下沿 $i$ 向 $y$ 取向的平均净数。

以下钉住 $s_a=e_X$，用方括号表示钉住后的平均，省略 $K^a$ 的上标。其余点是纵场非负的铁磁图。写
$$
         m_i=[X_i]=G_{ia},\qquad C_{iy}=\operatorname{Cov}(X_i,X_y).
$$
由共同旋转平均，$d(d-1)\langle W_{iy}W_{ab}\rangle/2$ 是外积内积
$(s_i\cdot s_a)(s_y\cdot s_b)-(s_i\cdot s_b)(s_y\cdot s_a)$ 的平均。再在钉住后的 $d-1$ 根横轴上平均，得
$$
   j_{iy}(a,b)=\frac{J_{ab}}{G_{iy}}
              [X_i Y_bY_y-X_yY_bY_i],\qquad
   p_y(a,b)=\frac{J_{ab}K_{by}}{m_y}\quad(a\ne y).
                                                                    \tag{3}
$$
横向核逐项非负，来自给定其余坐标后的铁磁符号。若 $a=y$，(3) 的第一项为零，只余负号。若 $a=i$，(1) 为等号。以下取 $a\ne y,i$。

## 保留两个交换次序的三点式

对任意点 $b$，可与 $i,y$ 重合，令
$$
            P=[Y_i Z_y Y_b Z_b]\ge0.
$$
这个非负性由实配对直接得到。以下是[三点核逐列估计](../../../ising-to-o-n/work/embedding/association/response.md#保留另一列和逐点误差)的反向两列取法，此处由[实向量场的配对路 (1)](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)处理到 $d=3$。有
$$
    \boxed{\quad
     |\operatorname{Cov}(X_i,Y_bY_y)-\operatorname{Cov}(X_y,Y_bY_i)|^2
             \le4(K_{iy}+C_{iy})(K_{ib}K_{yb}-P).
              \quad}                                                 \tag{4}
$$
确实在本图额外加 $tY_b$，记新平均为 $[\ ]_t$。$Z$ 始终是空轴，对任意实 $c$，实配对路的协方差支配给
$$
      \operatorname{Cov}_t(Y_i+c t X_i,Y_y-c t X_y)
                            \le (1+c^2t^2)[Z_i Z_y]_t .
$$
在零处取等。由横向旋转，
$$
   [Y_iY_yY_b^2]-[Z_iZ_yY_b^2]=2[Y_i Z_y Y_b Z_b].
$$
例如用 $Y\to Z,Z\to -Y$ 的无穷小转动，分部 $Y_i Z_y Y_b^2$ 即得。因此
$$
      [Z_i Z_y]_t-\operatorname{Cov}_t(Y_i,Y_y)
                         =t^2(K_{ib}K_{yb}-P)+O(t^4).
$$
其余项的二次系数是 $c^2(K_{iy}+C_{iy})$ 减去 $c$ 乘 (4) 绝对值内的差。对所有 $c$ 非负即证 (4)。

## 由平方界得到单侧界

用 $|C_{iy}|\le K_{iy}$，取 (4) 的平方根并舍去 $P$。得到
$$
 \begin{aligned}
  [X_i Y_bY_y-X_yY_bY_i]
      &\le m_i K_{by}-m_yK_{bi}
                   +2\sqrt{(K_{iy}+C_{iy})K_{bi}K_{by}}\\
      &\le \left(m_i+\frac{K_{iy}+C_{iy}}{m_y}\right)K_{by}.
 \end{aligned}
$$
第二行只用 $m_y>0$ 配平方。另一方面
$$
        G_{iy}=m_i m_y+C_{iy}+(d-1)K_{iy}.
$$
代回 (3) 得 (1) 的第一步。用 $G_{iy}-m_i m_y\le d K_{iy}$ 和 $G_{iy}\ge m_i m_y$ 即得后两步。在删去 $a$ 后有 $i,y$ 的正强度路径时，$K_{iy}>0$ 由符号展开或实配对。对 $S$ 中的散度求和即得 (2)。
