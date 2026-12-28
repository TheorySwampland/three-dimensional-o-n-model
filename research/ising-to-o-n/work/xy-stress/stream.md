# 穿过格线的角流与平面流函数

**研究推导，待复核。** 三维临界全格自由 XY，取 W。沿用[两枚角流的读数](torque.md)的两组正交轴 $u,v$、极化 $A=a_*(uv^t+vu^t)$、一圈 $X$ 与有号系数 $L_X$。记
$$
       s=3 C_J/(4\pi),\qquad
       \epsilon=\det\nolimits_{e_1,e_2}(u,v)\in\{-1,1\}.
$$
由[零线正性给出的区间](collider.md)，$0\le\lambda\le s/4$。以下用此区间把三点判据改成竖直格线及竖直半面的读数。第一种不用切口，第二种与[角变分中的接触](torque.md#接触项与一个带号和)组成精确的无散流。两种判据的几何因子都有不依赖 $\lambda$ 的正下界。

## 在第三轴求和

对原格整数点 $x$ 及实向量 $w$ 定义
$$
         H_w(x)=\Lambda_u(X\,j_w(x)),\qquad
       j_w(x)=\sum_j w_j\beta_\chi\sin(\theta_{x+e_j}-\theta_x).
$$
以 $z=pu+qv$ 表平面整格点，$\rho=|z|$。则
$$
 \boxed{\begin{aligned}
 \sum_{l\in\mathbb Z}H_u(z+l e_3)
   &= \frac{4a_*L_X}{3 C_J}\frac{pq}{\rho^4}
          \left(2(s-\lambda)+8\lambda\,\frac{p^2}{\rho^2}\right)
             +o(\rho^{-2}),\\
 \sum_{l\in\mathbb Z}H_v(z+l e_3)
   &=\frac{4a_*L_X}{3 C_J}\frac1{\rho^2}
       \left(s\,\frac{q^2-p^2}{\rho^2}
             +8\lambda\,\frac{p^2 q^2}{\rho^4}-\lambda\right)
             +o(\rho^{-2}).
 \end{aligned}}                                                     \tag{1}
$$
绝对求和在取完 $\Lambda_u$ 后进行。误差对方向一致。当 $L_X=0$ 时均可改为 $O(\rho^{-2-\eta})$，某个 $\eta>0$。特别是
$$
      \lim_{\substack{r\to\infty\\ rv\ \text{为格点}}}
            r^2\sum_l H_v(rv+l e_3)
              =\frac{a_*}{\pi}(1-\lambda/s)L_X .                    \tag{2}
$$
系数在 $[3a_*/(4\pi),a_*/\pi]$ 内。

事实上 $|H_w(x)|\le C_w(1+|x|)^{-3}$，在零系数时多付 $|x|^{-\eta}$，见[远流逼近 (2)](torque.md#球面上的远端)。写 $\omega=x/|x|$，$U=\omega\cdot u,\ V=\omega\cdot v,\ Z=\omega\cdot e_3$。由同式及[三点张量 (3)](joint.md#两枚流和一枚应力)，
$$
   |x|^3(H_u,H_v,H_{e_3})(x)
    =\frac{a_*L_X}{C_J}
      \begin{pmatrix}
       (2s-2\lambda+10\lambda U^2)UV\\
       s(V^2-U^2)+10\lambda U^2V^2-2\lambda Z^2\\
       (s+2\lambda+10\lambda U^2)VZ
      \end{pmatrix}
      +o(1).
$$
按竖向 Riemann 和取极限。三个所需积分分别是
$$
 \int_{\mathbb R}(1+t^2)^{-5/2}dt=4/3,\qquad
 \int_{\mathbb R}(1+t^2)^{-7/2}dt=16/15,\qquad
 \int_{\mathbb R}\frac{t^2\,dt}{(1+t^2)^{5/2}}=2/3 ,
$$
给出 (1) 和 (2)。

## 补回原格接触

将 $X=\sum_e c_e\cos D_e\theta$ 写成一圈所在平面上各弦的和。以 $P_e$ 表同一平面上从各弦起点到终点的一条最短格路的有向边表，亦可取所有最短路的平均。定义
$$
          J_i^*(z)=\sum_l H_{e_i}(z+l e_3)
                       +\sum_e c_e F_u(\xi_e)P_e(z,z+e_i),
                            \qquad i=1,2 .                          \tag{3}
$$
这里 $F_u$ 为[固定整数弦的投影](length.md)。由[角 Ward 式 (4)](torque.md#接触项与一个带号和)，$J^*$ 是平面上的无散流。确实将任意平面有限测试乘上第三坐标的对称长截断，第三方向端部的贡献按 $H$ 的上界趋零。格路项给弦的末端值减首端值，恰好抵消余下的右端。

在平面对偶格上有唯一趋于零的实函数 $h$，使
$$
 \begin{aligned}
     J_1^*(z)&=\epsilon\big\{h(z+(e_1+e_2)/2)
                                  -h(z+(e_1-e_2)/2)\big\},\\
     J_2^*(z)&=-\epsilon\big\{h(z+(e_1+e_2)/2)
                                  -h(z+(-e_1+e_2)/2)\big\}.
 \end{aligned}                                                      \tag{4}
$$
无散保证沿对偶路积分与路径无关，$J_i^*=O((1+|z|)^{-2})$ 给向无穷处的径向极限，半径 $\rho$ 上方形边界的振幅只有 $O(1/\rho)$，所以可共同归零。改变固定补路只改有界集内的值。每个远处的 $h$ 都是从该处引出一条远离原点的对偶射线，读取原三维格中相应竖直半面穿过的 $H$，含 (4) 的方向号。

在对偶格点 $x=pu+qv$，令 $\rho=|x|$。有
$$
 \boxed{\quad
      h(x)=-\frac{a_* L_X}{\pi}\,\frac p{\rho^2}
                \left(1-\frac{\lambda}{s}
                             +\frac{2\lambda}{s}\frac{p^2}{\rho^2}\right)
                              +o(\rho^{-1}) .
       \quad}                                                       \tag{5}
$$
当 $L_X=0$，误差可改为 $O(\rho^{-1-\eta})$。确实将主式看作平面上的光滑函数，沿 $v$ 的导数和沿 $u$ 的负导数恰为 (1) 两行的主项。按 (4) 换成格差后只有 $O(\rho^{-3})$ 的误差。沿最大坐标向外累加便得 (5)。

### 两种模板各自只要一个半面

在对偶格取 $x_R$ 满足 $|x_R-Ru|\le1$。则
$$
                   -R h(x_R)\longrightarrow
                           \frac{a_*}{\pi}(1+\lambda/s)L_X .         \tag{6}
$$
右侧的几何因子在 $[a_*/\pi,5a_*/(4\pi)]$。故只要在一列无界 $R$ 上得 $-h(x_R)\ge c/R$ 即足够，亦可用 $\limsup_R(-R^{1+\eta}h(x_R))=+\infty$。若取一般固定方向，只须 $p/\rho$ 有正下界，因为 (5) 中括号在 $[3/4,5/4]$。

当 $X$ 为对角型，$u,v$ 构成左手系，(4) 正好反转两处方向。面元型时 $\epsilon=1$。例如面元型的 $x_R=(R+1/2,1/2)$ 可沿第一轴正向读，
$$
                h(x_R)=\sum_{m\ge R+1}\sum_{l\in\mathbb Z}
                             H_{e_2}((m,0,l))
$$
对足够大的整数 $R$ 成立。这里第一轴尾在原格已绝对可和。没有把无限半面的普通随机通行量当成平方可积变量。

以上半面上的符号尚未从 (3) 推出。接触总量的一阶矩有已知正号，(5)–(6) 还要求远处的流函数保留负向主项。
